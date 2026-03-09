#!/usr/bin/env bash
# WebGazer loads MediaPipe face_mesh from the same origin. This script
# downloads the required assets so "npx serve" can serve them at /mediapipe/face_mesh/

set -e
BASE="https://cdn.jsdelivr.net/npm/@mediapipe/face_mesh@0.4.1633559619"
DIR="$(dirname "$0")/mediapipe/face_mesh"
mkdir -p "$DIR"
echo "Downloading MediaPipe face_mesh assets into $DIR ..."
curl -sS -o "$DIR/face_mesh.binarypb" "$BASE/face_mesh.binarypb"
curl -sS -o "$DIR/face_mesh_solution_packed_assets_loader.js" "$BASE/face_mesh_solution_packed_assets_loader.js"
curl -sS -o "$DIR/face_mesh_solution_simd_wasm_bin.js" "$BASE/face_mesh_solution_simd_wasm_bin.js"
curl -sS -o "$DIR/face_mesh_solution_packed_assets.data" "$BASE/face_mesh_solution_packed_assets.data"
curl -sS -o "$DIR/face_mesh_solution_simd_wasm_bin.wasm" "$BASE/face_mesh_solution_simd_wasm_bin.wasm"
echo "Done. Restart or refresh the page so the gaze model can load."
