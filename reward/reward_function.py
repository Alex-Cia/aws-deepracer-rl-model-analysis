def reward_function(params):
    # Read input parameters
    track_width = params['track_width']
    distance_from_center = params['distance_from_center']
    all_wheels_on_track = params['all_wheels_on_track']
    speed = params['speed']
    steering_angle = abs(params['steering_angle'])
    progress = params['progress']
    is_offtrack = params['is_offtrack']
    closest_objects = params.get('closest_objects', [0.5])  # Default to 0.5 if Lidar data is not available

    # Initialize reward
    reward = 1.0

    # Reward for staying near the center line
    if all_wheels_on_track:
        reward = 1.0 - (distance_from_center / (track_width / 2))
    else:
        reward = 1e-3  # Minimum reward if off track

    # Penalize sharp steering angles
    if steering_angle > 15:
        reward *= 0.8

    # Additional penalty for off-track behavior
    if is_offtrack:
        reward -= 1.0

    # Reward for controlled speed through corners
    if steering_angle < 10 and all_wheels_on_track:
        reward += 0.1 * speed
    elif steering_angle >= 10 and speed < 2:
        reward += 0.05 * speed

    # Reward for maintaining a safe distance from obstacles
    if closest_objects and min(closest_objects) > 0.5:
        reward += 0.1

    # Additional reward for progress
    reward += 0.1 * progress

    return float(reward)
