
import json, os
from flask import request, g
from config import Config

def load_translations(lang):
    path = os.path.join(os.path.dirname(__file__), 'i18n', f'{lang}.json')
    if not os.path.exists(path):
        path = os.path.join(os.path.dirname(__file__), 'i18n', f'{Config.DEFAULT_LANG}.json')
    with open(path,'r',encoding='utf-8') as f:
        return json.load(f)

def get_lang_from_request():
    q = request.args.get('lang')
    if q in Config.SUPPORTED_LANGS: return q
    c = request.cookies.get('lang')
    if c in Config.SUPPORTED_LANGS: return c
    return Config.DEFAULT_LANG

def inject_i18n(app):
    @app.before_request
    def _set():
        g.lang = get_lang_from_request()
        g.t = load_translations(g.lang)
    @app.context_processor
    def _ctx():
        return {'t': getattr(g,'t',{}),'lang': getattr(g,'lang', Config.DEFAULT_LANG)}
