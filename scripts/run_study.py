"""Review commands by default; --execute runs a declared study sequentially."""

import argparse
import shlex
import subprocess
import sys
from pathlib import Path

from covgen.api import load_config
from covgen.io import read_json


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--plan', required=True)
    parser.add_argument('--out', required=True)
    parser.add_argument('--responses', required=True)
    parser.add_argument('--api-config')
    parser.add_argument('--lock')
    parser.add_argument('--execute', action='store_true')
    args = parser.parse_args()
    plan = read_json(args.plan)
    if plan['phase'] not in ('pilot', 'formal'):
        parser.error('phase must be pilot or formal')
    if plan['phase'] == 'formal' and not args.lock:
        parser.error('formal requires --lock created after independent review')
    for key in ('runs', 'case_limit', 'random_count', 'max_calls'):
        if type(plan[key]) is not int or plan[key] < 1:
            parser.error(f'{key} must be positive')
    if type(plan['max_rounds']) is not int or plan['max_rounds'] < 0:
        parser.error('max_rounds must be nonnegative')
    for key in ('fixed_rounds', 'include_control', 'mutation'):
        if type(plan[key]) is not bool:
            parser.error(f'{key} must be boolean')
    if plan['include_control'] and not plan['fixed_rounds']:
        parser.error('feedback ablation requires fixed_rounds')
    if args.api_config and load_config(args.api_config)['max_calls'] > plan['max_calls']:
        parser.error('API config max_calls exceeds the declared study cap')
    common = ['--out', args.out, '--phase', plan['phase'], '--case-limit', str(plan['case_limit']),
              '--max-rounds', str(plan['max_rounds']), '--spec-mode', plan['spec_mode'],
              '--random-count', str(plan['random_count'])]
    if plan['fixed_rounds']:
        common.append('--fixed-rounds')
    if plan['mutation']:
        common.append('--mutation')
    if args.lock:
        common.extend(['--lock', args.lock])
    # P1 once, followed by independent seed blocks; no concurrent timing measurements.
    runs = [('manual', 0)]
    for seed in range(plan['runs']):
        runs.extend((method, seed) for method in
                    (['random', 'direct', 'guided', 'unguided'] if plan['include_control'] else
                     ['random', 'direct', 'guided']))
    for method, seed in runs:
        command = [sys.executable, '-m', 'covgen.cli', 'run', '--method', method,
                   '--seed', str(seed), *common]
        if method in ('direct', 'guided', 'unguided'):
            command.extend(['--responses', str(Path(args.responses) / f'seed-{seed}')])
            if args.api_config:
                command.extend(['--backend', 'api', '--api-config', args.api_config,
                                '--api-ledger', str(Path(args.responses) / 'api-usage.json')])
        print(shlex.join(command), flush=True)
        if args.execute:
            subprocess.run(command, check=True)
            result_path = Path(args.out) / method / f'seed-{seed}/result.json'
            if not result_path.exists():
                print('Study paused: response or request budget is missing; resume the same command.')
                return
    if args.execute:
        subprocess.run([sys.executable, '-m', 'covgen.cli', 'summarize', '--phase', plan['phase'],
                        '--input', args.out, '--out', str(Path(args.out) / 'analysis')], check=True)


if __name__ == '__main__':
    main()
