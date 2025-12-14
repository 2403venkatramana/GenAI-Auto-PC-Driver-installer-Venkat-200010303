
from flask import Flask, jsonify, request
from ..detection import windows as win_det
from ..install import windows as win_inst
from ..repo.repository import DriverRepository
from ..recommend.engine import RecommendationEngine
from pathlib import Path

app = Flask(__name__)

@app.get('/devices')
def devices():
    return jsonify(win_det.get_pnp_devices())

@app.get('/drivers')
def drivers():
    return jsonify(win_det.get_installed_drivers_dism())

@app.post('/install')
def install():
    data = request.json or {}
    inf = data.get('inf')
    if not inf:
        return jsonify({'error': 'inf required'}), 400
    ok = win_inst.add_and_install_inf(inf)
    return jsonify({'success': ok})

@app.get('/')
def root():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
