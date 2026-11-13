def calculate_fleet_kpis(robots):
# Calculates the fleet metrics across the list of robots
    total_robots = len(robots)

    if total_robots == 0:
        return {
            "total_robots": 0,
            "active_count": 0,
            "availability_pct": 0.0,
            "avg_battery": 0.0,
            "total_parcels": 0
        }

    active_count = sum(1 for r in robots if r["operational_status"] == "Active")  # Counts the number of active robots

    availability_pct = round((active_count / total_robots) * 100, 1) # Calculates the percentage of active robots

    total_parcels = sum(r["metrics"]["parcels_handled"] for r in robots) # Calculates the total number of parcels that have been handled
    
    total_completed_jobs = sum(r["metrics"]["completed_jobs"] for r in robots) # Calulcates the total number of jobs completed

    return {
        "total_robots": total_robots,
        "active_count": active_count,
        "availability_pct": availability_pct,
        "total_parcels": total_parcels,
        "total_completed_jobs": total_completed_jobs
    }