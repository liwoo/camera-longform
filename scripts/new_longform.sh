#!/bin/zsh
# Scaffold a camera long-form project: engine (Remotion) + folders, node_modules shared from one install (disk is tight on this Mac).
# usage: new_longform.sh <workdir e.g. .context/<slug>>
set -e
W=${1:?workdir}; SK=${0:A:h:h}; SHARED=${CL_ENGINE_CACHE:-~/.cache/camera-longform-engine}
mkdir -p $W/{audio,out/chunks,preview} && cd $W
if [[ ! -d $SHARED/node_modules ]]; then
  mkdir -p $SHARED && cp $SK/assets/engine/package.json $SHARED/ && (cd $SHARED && npm i --no-audit --no-fund >/dev/null) && echo "installed engine deps in $SHARED"
fi
mkdir -p remotion && cp -R $SK/assets/engine/. remotion/ && ln -sfn $SHARED/node_modules remotion/node_modules
mkdir -p remotion/public/{shots,logos,audio} && [[ -s remotion/public/shots/shots.json ]] || echo '{}' > remotion/public/shots/shots.json
cp -n $SK/scripts/build_template.py build.py 2>/dev/null || true
[[ -s hook_picks.json ]] || echo '{"clips": [], "headline": ["Three", "^^word^^", "headline."]}' > hook_picks.json
[[ -s shoot_jobs.json ]] || echo '[]' > shoot_jobs.json
echo "scaffolded $PWD  (engine: remotion/, scenes: build.py, sources: shoot_jobs.json, hook: hook_picks.json)"
df -h / | tail -1
