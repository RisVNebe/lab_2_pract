from flask import Blueprint, jsonify
from sqlalchemy import func, desc
from app.schemas.aggregate import all_buildings_schema, stat_schema
from app.models.aggregate import (
    get_all_buildings,
    get_stats_by_country,
    get_stats_by_year,
    get_stats_by_type
)

aggregate_bp = Blueprint('aggregate', __name__)

@aggregate_bp.route('/all/', methods=['GET'])
def all_buildings():
    results = get_all_buildings()
    return jsonify({
        "success": True,
        "all_buildings": all_buildings_schema.dump(results)
    }), 200

@aggregate_bp.route('/country/', methods=['GET'])
def country_stats():
    stats = get_stats_by_country()
    return jsonify({
        "success": True,
        "stat": stat_schema.dump(stats)
    }), 200

@aggregate_bp.route('/year/', methods=['GET'])
def year_stats():
    stats = get_stats_by_year()
    return jsonify({
        "success": True,
        "stat": stat_schema.dump(stats)
    }), 200

@aggregate_bp.route('/type/', methods=['GET'])
def type_stats():
    stats = get_stats_by_type()
    return jsonify({
        "success": True,
        "stat": stat_schema.dump(stats)
    }), 200