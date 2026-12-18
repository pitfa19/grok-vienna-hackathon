#!/bin/sh
# setup.sh: three instances of anpit intelligence on one machine, one bot each.
#   T3BIN   the t3 command to run (default: t3)      PROVIDER/MODEL  the engine behind every bot
set -e
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd)
T3BIN=${T3BIN:-t3}   # e.g. "node /path/to/anpit-intelligence/apps/server/dist/bin.mjs"; PROVIDER=${PROVIDER:-claudeAgent}; MODEL=${MODEL:-claude-sonnet-5-5}
HOMES=${ANPIT_HOME:-$HOME/.anpit}; WS=$REPO/workspaces
port() { case $1 in ivan) echo 4101;; ana) echo 4102;; marko) echo 4103;; esac; }
name() { case $1 in ivan) echo Ivan;; ana) echo Ana;; marko) echo Marko;; esac; }
role() { case $1 in ivan) echo Director;; *) echo "Estate agent";; esac; }
seed() { case $1 in ivan) echo director;; *) echo $1;; esac; }
mkdir -p "$HOMES"; echo '{"people":{}}' > "$HOMES/people.json"
for p in ivan ana marko; do
  w=$WS/$p; rm -rf "$w"; mkdir -p "$w/private" "$w/shared" "$w/specs"
  cp -R "$REPO/seed/shared/." "$w/shared/"; [ -d "$REPO/seed/$(seed $p)" ] && cp -R "$REPO/seed/$(seed $p)/." "$w/private/"
  printf '# To-do list of %s\n\n' "$(name $p)" > "$w/todo.md"
  cp "$HERE/ping" "$w/ping"; chmod +x "$w/ping"
  [ $p = ivan ] && { cp "$HERE/audit" "$w/audit"; chmod +x "$w/audit"; }
  if ! lsof -nP -iTCP:$(port $p) -sTCP:LISTEN >/dev/null 2>&1; then
    nohup $T3BIN serve --base-dir "$HOMES/$p" --port $(port $p) --no-browser > "$HOMES/$p.log" 2>&1 &
    sleep 8
  fi
  $T3BIN project add --base-dir "$HOMES/$p" --title "$(name $p)" "$w" >/dev/null 2>&1 || true
done
for p in ivan ana marko; do
  w=$WS/$p; admin=""; [ $p = ivan ] && admin=$(cat "$HERE/admin.md")
  python3 - "$HERE/rules.md" "$(name $p)" "$(role $p)" "$admin" > "$HOMES/$p.rules" <<'PY'
import sys
t = open(sys.argv[1]).read()
print(t.replace("{NAME}", sys.argv[2]).replace("{ROLE}", sys.argv[3]).replace("{ADMIN}", sys.argv[4]))
PY
  out=$($T3BIN thread start --base-dir "$HOMES/$p" --provider "$PROVIDER" --model "$MODEL" --title "$(name $p)'s bot" --wait --json "$w" - < "$HOMES/$p.rules")
  echo "$p: $out" | cut -c1-260
  python3 - "$HOMES/people.json" "$p" "$(name $p)" "$(role $p)" "$HOMES/$p" "$out" <<'PY'
import json, sys
f, key, name, role, home, out = sys.argv[1:7]
d = json.load(open(f)); t = json.loads(out[out.index("{"):])
d["people"][key] = {"name": name, "role": role, "home": home, "thread": t["threadId"]}
json.dump(d, open(f, "w"), indent=1)
PY
done
for p in ivan ana marko; do
  python3 - "$HOMES/people.json" "$p" "$WS/$p/people.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1])); d["me"] = sys.argv[2]; json.dump(d, open(sys.argv[3], "w"), indent=1)
PY
done
echo "ready: $HOMES/people.json"
