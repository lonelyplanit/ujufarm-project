from flask import Flask, request, jsonify
from flask_cors import CORS
from app.core.config import settings
from app.api.location import location_bp

def create_app():
    """Flask 애플리케이션 팩토리"""
    app = Flask(__name__)
    
    # CORS 설정
    CORS(app, origins=settings.allowed_origins)
    
    # 블루프린트 등록
    app.register_blueprint(location_bp, url_prefix='/api/v1')
    
    @app.route('/')
    def root():
        """루트 엔드포인트"""
        return jsonify({
            "message": "스마트팜 위치 정보 API에 오신 것을 환영합니다!",
            "docs": "/docs",
            "health": "/api/v1/health"
        })
    
    @app.route('/ping')
    def ping():
        """핑 테스트"""
        return jsonify({"message": "pong"})
    
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"error": "Not Found", "message": "요청한 리소스를 찾을 수 없습니다."}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({"error": "Internal Server Error", "message": "서버 내부 오류가 발생했습니다."}), 500
    
    return app

app = create_app()

if __name__ == '__main__':
    app.run(
        host=settings.host,
        port=settings.port,
        debug=settings.debug
    )

