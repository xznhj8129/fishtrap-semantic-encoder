# What MSP, MAVLink and CoT are talking about

It only got what each field does. The names are written next to it afterwards, and **nobody has checked it**.

4293 fields became 649 things. 51 things are in all three.

## Objects

Things that come together again in another protocol. An object has no name, only a number.

### 1

Seen in point (CoT), vertex (CoT), ADSB_VEHICLE (MAVLink), AHRS2 (MAVLink), AHRS3 (MAVLink), AIS_VESSEL (MAVLink), AVSS_DRONE_POSITION (MAVLink), BATTLE_DAMAGE_ASSESSMENT (MAVLink), and 55 more

| CoT | MSP | MAVLink |
|---|---|---|
|  | timeMs, min, last_seen_ms | time_usec, timestamp, usec |
| lon | longitude, lonTarget, poiLongitude | lon, lng, longitude |
| lat | latitude, latTarget, poiLatitude | lat, latitude, lat_int |
|  | weightXYGPSP, eph, hPosAccuracy | h_acc, horiz_accuracy, horizontal_accuracy |
| course | directionToHome, trueYaw | yaw, hdg, direction |
|  | fixType, gpsFixType, gpsStatus | fix_type, gps_fix_type, satellite_used |
|  | nedVelEast, localVelocityEast, gpsVelE | vy, ve |
|  | numSat, satellitesInView, gpsNumSat | satellites_visible, gps_nsat, numSats |
|  | nedVelNorth, localVelocityNorth, gpsVelN | vx, vn |
|  | gpsHeartbeat, packetCount, year | rtk_health, authentication_state, satellite_prn |
|  | nedVelDown, localVelocityUp | vx, vd |
|  | hdop, hdopTensDigit | eph, hdop |
|  | epv, vPosAccuracy | vert_accuracy, raim_vfom, vacc_est |
|  | hdopUnitsDigit, gpsWeek | wn, time_week |
|  | lastMessageDt, msTOW | tow, time_week_ms |

### 2

Seen in BATTERY_INFO (MAVLink), BATTERY_STATUS (MAVLink), BATTERY_STATUS_V2 (MAVLink), SENS_BATMON (MAVLink), SENS_MPPT (MAVLink), SMART_BATTERY_INFO (MAVLink), SYS_STATUS (MAVLink), MSP2_INAV_ANALOG (MSP), and 12 more

| CoT | MSP | MAVLink |
|---|---|---|
|  | vbatScale | discharge_minimum_voltage, Vcc, voltage |
|  | capacityUnit, profileAndBattProfile, remainingCapacity | battery_remaining, cycle_count, id |
|  | vbatSource, vbat, vbatScaled | voltage, voltage_battery, nominal_voltage |
|  | scale, currentScale | current_battery, adc121_cspb_amp, pwr_brd_analog_amp |
|  | capacityWarning, capAlarm, batteryFlags | weight, operationstatus, fault_bitmask |
|  | vbatMaxCell | charging_maximum_voltage, cellvoltage1, voltages |
|  | vbatWarningCell | charging_minimum_voltage, cellvoltage5, voltages_ext |
|  | capacityCritical, mAhDrawn | current_consumed, capacity_full_specification, design_capacity |
|  | capacityValue, capacity | mode, capacity_full, full_charge_capacity |
|  | vbatMinCell | resting_minimum_voltage |
|  | offset, currentOffset, batteryState | id, batterystatus |
|  | cellCount | cells_in_series, cellvoltage3 |

### 3

Seen in HIL_CONTROLS (MAVLink), MSP_SIMULATOR (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| opex | debugFlags | mode |
|  | magX | aux1 |
|  | stabilizedThrottle | yaw_rudder |
|  | gyroX | aux4 |
|  | gyroY | aux3 |
|  | gyroZ | aux2 |

### 4

Seen in ADSB_VEHICLE (MAVLink), AHRS2 (MAVLink), AHRS3 (MAVLink), AIS_VESSEL (MAVLink), ASLCTRL_DATA (MAVLink), ATTITUDE (MAVLink), ATTITUDE_QUATERNION (MAVLink), ATTITUDE_QUATERNION_COV (MAVLink), and 19 more

| CoT | MSP | MAVLink |
|---|---|---|
| lon | longitude, lonTarget, poiLongitude | lon, lng, longitude |
|  | failsafeFWYawRate, yawRate, stabYawRate | ygyro, yawspeed, angular_velocity_y |
| hae | gpsAlt, mslAltitude | alt, altitude, relative_alt |
|  | manualRollRate, overrideMask, bodyRateX | rollspeed, body_roll_rate, vel_roll |
|  | failsafeFWRollAngle, roll, attitudeRoll | roll, roll_max, RollAngle |
|  | speed, gpsSpeed | vx, vel, groundspeed |
| roll | pitchToThrottle, manualPitchRate, imuPitch | pitchspeed, body_pitch_rate, pitch |
|  | nedVelEast, localVelocityEast, gpsVelE | vy, ve |
| eYaw | attitudeYaw | error_yaw, accuracy_yaw, yaw |

### 5

Seen in AVSS_DRONE_IMU (MAVLink), CONTROL_SYSTEM_STATE (MAVLink), HIGHRES_IMU (MAVLink), HIL_SENSOR (MAVLink), HIL_STATE (MAVLink), HIL_STATE_QUATERNION (MAVLink), LOCAL_POSITION_NED_COV (MAVLink), RAW_IMU (MAVLink), and 8 more

| CoT | MSP | MAVLink |
|---|---|---|
|  | failsafeFWYawRate, yawRate, stabYawRate | ygyro, yawspeed, angular_velocity_y |
|  | accGainX, accX | xacc, acc_x, ax |
|  | accGainY, accY | yacc, ay, y_acc |
|  | accGainZ, accZ | zacc, az, z_acc |
|  | gyroZ | zgyro |
|  | magGainZ, magZ | zmag, diag_z |
|  | magY | ymag |
|  | magX | xmag |

### 6

Seen in AIRSPEED_AUTOCAL (MAVLink), AIS_VESSEL (MAVLink), GPS2_RAW (MAVLink), GPS_RAW_INT (MAVLink), HIGH_LATENCY (MAVLink), HIL_GPS (MAVLink), MSP_RAW_GPS (MSP), MSP_SIMULATOR (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| lon | longitude, lonTarget, poiLongitude | lon, lng, longitude |
|  | speed, gpsSpeed | vx, vel, groundspeed |
|  | fixType, gpsFixType, gpsStatus | fix_type, gps_fix_type, satellite_used |
|  | nedVelEast, localVelocityEast, gpsVelE | vy, ve |
|  | nedVelNorth, localVelocityNorth, gpsVelN | vx, vn |
|  | numSat, satellitesInView, gpsNumSat | satellites_visible, gps_nsat, numSats |
|  | weightXYGPSV, gpsVelD | epv, vdop, vz |
|  | groundCourse, gpsCourse, headingDeg | cog, heading, COG |

### 7

Seen in ADSB_VEHICLE (MAVLink), AIS_VESSEL (MAVLink), UAVIONIX_ADSB_OUT_CFG (MAVLink), MSP2_ADSB_VEHICLE (MSP), MSP2_ADSB_VEHICLE_LIST (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | alt, rangefinderAltitude, baroAltitude | altitude_terrain, alt, altitude_type |
|  | tslc, uptime_sec | uptime_sec, tslc, time_last_baseline_ms |
| type | emitterType | type, uri_type, ua_type |
|  | groundCourse, gpsCourse, headingDeg | cog, heading, COG |
| callsign | callsign | bus, callsign |
|  | icao | ICAO_address, ICAO, MMSI |
|  | horVelocity | hor_velocity, velNS |

### 8

Seen in MAG_CAL_PROGRESS (MAVLink), MAG_CAL_REPORT (MAVLink), MSP_SET_CALIBRATION_DATA (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| north | magDeclination, magAlign, magHardware | direction_x, old_orientation, mag_declination |
|  | magGainZ, magZ | zmag, diag_z |
|  | magGainX | compass_id, compass_variance, mag_ratio |
|  | magGainY | direction_y, new_orientation |
|  | magZeroZ | cal_mask |
|  | magZeroX | autosaved |

### 9

Seen in COMPASSMOT_STATUS (MAVLink), MAG_CAL_REPORT (MAVLink), SET_MAG_OFFSETS (MAVLink), MSP_CALIBRATION_DATA (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | magGainZ, magZ | zmag, diag_z |
| azimuth | magZeroZ | mag_ofs_z, CompensationZ, ofs_z |
|  | magZeroY | mag_ofs_y, CompensationY, ofs_y |
|  | magGainX | compass_id, compass_variance, mag_ratio |
|  | magZeroX | mag_ofs_x, CompensationX, ofs_x |
|  | magGainY | direction_y, new_orientation |

### 10

Seen in MOTION_CUE_EXTRA (MAVLink), MOTION_PLATFORM_STATE (MAVLink), SENSOR_OFFSETS (MAVLink), MSP_CALIBRATION_DATA (MSP), MSP_SET_CALIBRATION_DATA (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | accGainX, accX | xacc, acc_x, ax |
| azimuth | magZeroZ | mag_ofs_z, CompensationZ, ofs_z |
|  | magZeroY | mag_ofs_y, CompensationY, ofs_y |
|  | accZeroZ | acc_z, accel_cal_z, vibration_z |
|  | magZeroX | mag_ofs_x, CompensationX, ofs_x |
|  | accZeroY | acc_y, accel_cal_y |

### 11

Seen in CELLULAR_STATUS (MAVLink), GSM_LINK_STATUS (MAVLink), MLRS_RADIO_LINK_INFORMATION (MAVLink), MLRS_RADIO_LINK_STATS (MAVLink), MSP2_COMMON_SET_MSP_RC_INFO (MSP), MSP2_COMMON_SET_MSP_RC_LINK_STATS (MSP), MSP2_INAV_GET_LINK_STATS (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | rssi, rssiSource, rssiPercent | rssi, tx_rssi2 |
|  | downlinkLQ, downlinkTxPower | signal_quality, remrssi, tx_snr2 |
| relation | sublinkID | type, flags, gsm_link_type |
|  | uplinkRSSI_dBm | tx_receive_sensitivity, tx_rssi1, rsrp_rscp |
|  | uplinkLQ | rx_LQ_rc, rsrq, rx_quality |
|  | uplinkSNR, uplinkTxPower | tx_level, tx_snr1 |

### 12

Seen in NAV_FILTER_BIAS (MAVLink), MSP_ADVANCED_CONFIG (MSP), MSP_FILTER_CONFIG (MSP), MSP_RX_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | bfCompatRcInterpolationInt, legacyGyroSync, bfCompatDeltaMethod | accel_0 |
|  | bfCompatAirModeThreshold, gyroSyncDenom, bfCompatDtermNotchCutoff | accel_1 |
|  | bfCompatFpvCamAngle, pidProcessDenom, bfCompatGyroNotch2Cutoff | gyro_1 |
|  | bfCompatRcInterpolation, bfCompatGyroNotch2Hz | gyro_0 |
|  | legacyGyroNotchCutoff | v1, accel_2 |

### 13

Seen in UAVIONIX_ADSB_OUT_DYNAMIC (MAVLink), MSP2_ADSB_VEHICLE (MSP), MSP2_ADSB_VEHICLE_LIST (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | alt, rangefinderAltitude, baroAltitude | altitude_terrain, alt, altitude_type |
|  | lon | operator_longitude, gpsLon, lon |
|  | maxVehicles, index, ignorePlaneAboveMeLimit | state, rfSelect |
|  | lat | gpsLat, lat |
|  | horVelocity | hor_velocity, velNS |

### 14

Seen in image (CoT), DATA_TRANSMISSION_HANDSHAKE (MAVLink), STORAGE_INFORMATION (MAVLink), VIDEO_STREAM_INFORMATION (MAVLink)

| CoT | MSP | MAVLink |
|---|---|---|
| mimecsv, mime | platformType, vtxDeviceType | type, storage_usage, storage |
| size | totalSize, totalSpaceKB | total_capacity, storage_total, size |
| mime |  | jpg_quality, data, progress |
| width |  | resolution_h, width |
| height |  | resolution_v, height |

### 15

Seen in ONBOARD_COMPUTER_STATUS (MAVLink), STORAGE_INFORMATION (MAVLink), MSP_DATAFLASH_SUMMARY (MSP), MSP_SDCARD_SUMMARY (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | sdCardState | name, storage_type, flight_uuid |
| analysis | blackboxSupported, blackboxDevice, commCapabilities | available_capacity, mods_enabled, ram_total |
|  | usedSize, data, fsError | status, freemem32, ram_usage |
| size | totalSize, totalSpaceKB | total_capacity, storage_total, size |
|  | sectorCount, freeSpaceKB | used_capacity, storage_usage |

### 16

Seen in ATT_POS_MOCAP (MAVLink), CONTROL_SYSTEM_STATE (MAVLink), GIMBAL_REPORT (MAVLink), GLOBAL_VISION_POSITION_ESTIMATE (MAVLink), HOME_POSITION (MAVLink), LOCAL_POSITION_NED (MAVLink), LOCAL_POSITION_NED_COV (MAVLink), LOCAL_POSITION_NED_SYSTEM_GLOBAL_OFFSET (MAVLink), and 11 more

| CoT | MSP | MAVLink |
|---|---|---|
|  | itemPosition, posX, itemPositions | x, offset_x, x_pos |
|  | weightZBaroP, posZ, localPositionUp | z, offset_z, z_pos |
|  | velZ | vz, z_vel, vel_z |
|  | posY, localPositionEast | y, y_pos |
| speed | velX, speed | vx, vel, x_vel |
|  | velY | vy, y_vel, delta_velocity_y |

### 17

Seen in attitude (CoT), AHRS2 (MAVLink), AHRS3 (MAVLink), ASLCTRL_DATA (MAVLink), ATTITUDE (MAVLink), GIMBAL_DEVICE_INFORMATION (MAVLink), GIMBAL_MANAGER_INFORMATION (MAVLink), GIMBAL_REPORT (MAVLink), and 15 more

| CoT | MSP | MAVLink |
|---|---|---|
| pitch | pitchAlign, maxDiveAngle, failsafeFWPitchAngle | pitch, pitch_min, platform_setpoint_pitch |
| yaw | yaw, yawAlign, angleTargetYaw | yaw, yaw_min, YawAngle |
|  | failsafeFWRollAngle, roll, attitudeRoll | roll, roll_max, RollAngle |
|  | nedVelEast, localVelocityEast, gpsVelE | vy, ve |
|  | nedVelNorth, localVelocityNorth, gpsVelN | vx, vn |
|  | nedVelDown, localVelocityUp | vx, vd |

### 18

Seen in MISSION_ITEM (MAVLink), MISSION_ITEM_INT (MAVLink), TRAJECTORY_REPRESENTATION_WAYPOINTS (MAVLink), MSP_SET_WP (MSP), MSP_WP (MSP), MSP_WP_GETINFO (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | waypointIndex, waypointCount, activeWpNumber | idx, wp_num, end_index |
|  | action, activeWpAction | command, opaque_id, rally_points_id |
|  | param2 | param2 |
|  | param3 | param3 |
|  | flag, wpCapabilities | frame, command |

### 19

Seen in SENS_BATMON (MAVLink), MSP_BATTERY_STATE (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | amperage, type, temperature | discharge_maximum_current, adc121_cs1_amp, pwr_brd_digital_amp |
|  | vbatSource, vbat, vbatScaled | voltage, voltage_battery, nominal_voltage |
|  | offset, currentOffset, batteryState | id, batterystatus |
|  | cellCount | cells_in_series, cellvoltage3 |
|  | vbat, vbatActual | type, voltage |

### 20

Seen in BATTERY_INFO (MAVLink), SENS_BATMON (MAVLink), SMART_BATTERY_INFO (MAVLink), MSP2_INAV_ANALOG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | capacityUnit, profileAndBattProfile, remainingCapacity | battery_remaining, cycle_count, id |
|  | amperage, type, temperature | discharge_maximum_current, adc121_cs1_amp, pwr_brd_digital_amp |
|  | capacityWarning, capAlarm, batteryFlags | weight, operationstatus, fault_bitmask |
|  | capacityCritical, mAhDrawn | current_consumed, capacity_full_specification, design_capacity |
|  | vbat, vbatActual | type, voltage |

### 21

Seen in GLOBAL_VISION_POSITION_ESTIMATE (MAVLink), VICON_POSITION_ESTIMATE (MAVLink), VISION_POSITION_ESTIMATE (MAVLink), MSP2_INAV_FULL_LOCAL_POSE (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| pitch | pitchAlign, maxDiveAngle, failsafeFWPitchAngle | pitch, pitch_min, platform_setpoint_pitch |
| yaw | yaw, yawAlign, angleTargetYaw | yaw, yaw_min, YawAngle |
|  | itemPosition, posX, itemPositions | x, offset_x, x_pos |
|  | weightZBaroP, posZ, localPositionUp | z, offset_z, z_pos |
|  | failsafeFWRollAngle, roll, attitudeRoll | roll, roll_max, RollAngle |
|  | posY, localPositionEast | y, y_pos |

### 22

Seen in UAVCAN_NODE_INFO (MAVLink), UAVCAN_NODE_STATUS (MAVLink), MSP2_INAV_DRONECAN_NODES (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | timeMs, min, last_seen_ms | time_usec, timestamp, usec |
|  | tslc, uptime_sec | uptime_sec, tslc, time_last_baseline_ms |
| notify | health, accepted, state | health, error_code, onboard_control_sensors_health_extended |
|  | fcVersionPatch, vendor_status_code | firmware_version, flight_sw_version, hardware_version |
|  | mode, service_id | sub_mode, name |

### 23

Seen in SERVO_OUTPUT_RAW (MAVLink), MSP2_INAV_SERVO_CONFIG (MSP), MSP2_INAV_SET_SERVO_CONFIG (MSP), MSP_SERVO_CONFIGURATIONS (MSP), MSP_SET_SERVO_CONFIGURATION (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | max, servoOutputs | servo10_raw |
|  | min | servo1_raw |
|  | middle | servo3_raw |
|  | servoIndex, ruleIndex | servo9_raw |

### 24

Seen in image (CoT), CAMERA_FOV_STATUS (MAVLink), CAMERA_IMAGE_CAPTURED (MAVLink), CAMERA_INFORMATION (MAVLink)

| CoT | MSP | MAVLink |
|---|---|---|
| height |  | resolution_v, height |
| width |  | resolution_h, width |
| source |  | cam_idx, vendor_name, lat |
| resolution |  | sensor_size_v, alt, alt_camera |

### 25

Seen in HOME_POSITION (MAVLink), SET_HOME_POSITION (MAVLink), MSP2_INAV_FW_APPROACH (MSP), MSP2_INAV_SET_FW_APPROACH (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | landHeading1, targetHeading, headingTarget | q, nav_bearing, heading |
|  | landSlowdownMinAlt, approachAlt | approach_z |
|  | landSlowdownMaxAlt, landAlt | approach_x |
|  | approachIndex | approach_y |

### 26

Seen in sensor (CoT), DISTANCE_SENSOR (MAVLink), OBSTACLE_DISTANCE (MAVLink)

| CoT | MSP | MAVLink |
|---|---|---|
| range | distanceToHome, distanceMm | distance, range, current_distance |
| type | type, rangefinderHardware, rangefinderStatus | sensor_type, type |
| fov, vfov |  | vertical_fov, vfov, increment_f |
| fov |  | horizontal_fov, increment |

### 27

Seen in MLRS_RADIO_LINK_INFORMATION (MAVLink), MSP2_COMMON_SET_MSP_RC_INFO (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | downlinkLQ, downlinkTxPower | signal_quality, remrssi, tx_snr2 |
| relation | sublinkID | type, flags, gsm_link_type |
|  | mode | squawk, properties, mode_str |
| modulation | band | band_str, band_frequency, carrier_freq |

### 28

Seen in ILLUMINATOR_STATUS (MAVLink), LIMITS_STATUS (MAVLink), MSP_FAILSAFE_CONFIG (MSP), MSP_SET_FAILSAFE_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | failsafeProcedure | result, status, failed_sessions |
|  | failsafeRecoveryDelay, timerCount | runtime, last_recovery, spark_dwell_time |
|  | failsafeMinDistanceProc | breach_count, type_detected, destruction_pct |
|  | failsafeOffDelay | last_action |

### 29

Seen in UAVIONIX_ADSB_OUT_CFG (MAVLink), MSP2_ADSB_VEHICLE_LIST (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| type | emitterType | type, uri_type, ua_type |
|  | icao | ICAO_address, ICAO, MMSI |
|  | maxVehicles, index, ignorePlaneAboveMeLimit | state, rfSelect |
|  | adsbWarnDistance, distanceAlert, totalHeartbeatMsgs | rfHealth, fault, aircraftSize |

### 30

Seen in ICAROUS_KINEMATIC_BANDS (MAVLink), MSP2_INAV_MIXER (MSP), MSP2_INAV_SET_MIXER (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | mcMaxBankAngle, maxBankAngle, brakingBankAngle | yaw_max, max1 |
| mimecsv, mime | platformType, vtxDeviceType | type, storage_usage, storage |
|  | inputSource, appliedMixerPreset, mixerMode | type4, aux1, input_1 |
|  | hasFlaps | type5 |

### 31

Seen in EYE_TRACKING_DATA (MAVLink), MSP2_SENSOR_HEADTRACKER (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | pan | gaze_origin_y |
|  | tilt | gaze_origin_z |
|  | roll | gaze_origin_x |

### 32

Seen in attitude (CoT), spin (CoT), RWS_POSE (MAVLink), MSP2_INAV_RATE_PROFILE (MSP), MSP2_INAV_SET_RATE_PROFILE (MSP), MSP_SIMULATOR (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | nedVelNorth, localVelocityNorth, gpsVelN | vx, vn |
| ePitch | pitchRate, stabPitchRate, pitchWeight | accuracy_pitch, pitch |
| eRoll | rollRate, stabRollRate, stabilizedRoll | accuracy_roll |
| eYaw | attitudeYaw | error_yaw, accuracy_yaw, yaw |

### 33

Seen in GNSS_INTEGRITY (MAVLink), MSP_GPSSTATISTICS (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | gpsSbasMode, gpsBaudIndex, timeouts | rtk_rate, gsm_modem_type, status |
|  | gpsHeartbeat, packetCount, year | rtk_health, authentication_state, satellite_prn |
|  | epv, vPosAccuracy | vert_accuracy, raim_vfom, vacc_est |
|  | weightZGPSP, errors | hdg_acc, system_errors |

### 34

Seen in FUEL_STATUS (MAVLink), LOWEHEISER_GOV_EFI (MAVLink), MSP2_INAV_ANALOG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | capacityUnit, profileAndBattProfile, remainingCapacity | battery_remaining, cycle_count, id |
|  | capacityCritical, mAhDrawn | current_consumed, capacity_full_specification, design_capacity |
|  | cpuLoad, percentageRemaining | load, cpu_combined, percent_remaining |
|  | statsEnergyUnit, mWhDrawn | fuel_consumed, efi_fuel_consumed, consumed_fuel |

### 35

Seen in OPTICAL_FLOW (MAVLink), MSP2_INAV_OPTICAL_FLOW (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | motionY, quality | flow_y |
|  | flowRateX | flow_rate_x |
|  | flowRateY | flow_rate_y |

### 36

Seen in HIGH_LATENCY2 (MAVLink), MSP_SIMULATOR (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| lon | longitude, lonTarget, poiLongitude | lon, lng, longitude |
| hae | gpsAlt, mslAltitude | alt, altitude, relative_alt |
|  | speed, gpsSpeed | vx, vel, groundspeed |
|  | airspeed, variometer, windSpeed | airspeed, vert_accuracy, WindZ |
|  | featureMask, functionMask, configuredMaskLow | flags, base_mode, fault_flags |

### 37

Seen in SYS_STATUS (MAVLink), MSP2_INAV_STATUS (MSP), MSP_STATUS_EX (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | capacityUnit, profileAndBattProfile, remainingCapacity | battery_remaining, cycle_count, id |
|  | sensorStatus | flags, onboard_control_sensors_present, estimator_status |
|  | i2cErrors | I2Cerr, errors_comm, gcs_system_id |
|  | cpuLoad, percentageRemaining | load, cpu_combined, percent_remaining |

### 38

Seen in CAMERA_INFORMATION (MAVLink), CAMERA_STATUS (MAVLink), VIDEO_STREAM_INFORMATION (MAVLink), MSP_VTX_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | bandCount, profileCount, layoutCount | successful_sessions, count, status |
|  | pitMode | flags, engine_cut_off, shot |
| mimecsv, mime | platformType, vtxDeviceType | type, storage_usage, storage |
|  | channel | uri, p3, completed_captures |

### 39

Seen in HIGH_LATENCY (MAVLink), HIGH_LATENCY2 (MAVLink), MSP2_INAV_NAV_TARGET (MSP), MSP_RTH_AND_LAND_CONFIG (MSP), MSP_SET_RTH_AND_LAND_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| lon | longitude, lonTarget, poiLongitude | lon, lng, longitude |
| lat | latitude, latTarget, poiLatitude | lat, latitude, lat_int |
|  | altitudeTarget, rthAltitude, isSeaLevelRef | alt, z, altitude_sp |
|  | landHeading1, targetHeading, headingTarget | q, nav_bearing, heading |
|  | maxManualClimbRate, climbRate, rthClimbFirst | climb_rate, climb |

### 40

Seen in CAMERA_THERMAL_RANGE (MAVLink), EFI_STATUS (MAVLink), MSP2_INAV_OSD_ALARMS (MSP), MSP2_INAV_OSD_SET_ALARMS (MSP), MSP2_INAV_SET_TEMP_SENSOR_CONFIG (MSP), MSP2_INAV_TEMP_SENSOR_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | temp, imuTempMaxAlarm, alarmMax | temperature, temperature_air, TempAmbient |
|  | imuTempMinAlarm, alarmMin | temperature, min |
|  | baroTempMinAlarm | temperature, min_point_y, raw_temp |
|  | baroTempMaxAlarm, osdSymbol | max_point_y, intake_manifold_temperature, efi_mat |

### 41

Seen in AIRSPEED_AUTOCAL (MAVLink), MSP2_INAV_EZ_TUNE_SET (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | expo | ecu_index, efi_index, Pcz |
|  | enabled | sigma, state_z |
|  | stability | Pax |

### 42

Seen in ADAP_TUNING (MAVLink), MSP2_INAV_EZ_TUNE_SET (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | rate, rateTargetYaw | achieved |
|  | damping | PDmod, omega_dot, TSE_dot |
|  | enabled | sigma, state_z |

### 43

Seen in PID_TUNING (MAVLink), MSP2_INAV_FLIGHT_AXIS_RATE_OVERRIDE (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| yaw | speed, rateTargetRoll | turn_rate, SRate, demanded_rate_x |
|  | rate, rateTargetYaw | achieved |
|  | rateTargetPitch | desired |

### 44

Seen in contact (CoT), DEVICE_OP_READ (MAVLink), DEVICE_OP_WRITE (MAVLink)

| CoT | MSP | MAVLink |
|---|---|---|
| callsign | callsign | bus, callsign |
| phone |  | bank, mcc, enable_pin |
| email |  | address |

### 45

Seen in attitude (CoT), ASLCTRL_DATA (MAVLink), ATTITUDE (MAVLink), MOTION_PLATFORM_STATE (MAVLink), MSP2_INAV_FLIGHT_AXIS_ANGLE_OVERRIDE (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| pitch | pitchAlign, maxDiveAngle, failsafeFWPitchAngle | pitch, pitch_min, platform_setpoint_pitch |
| yaw | yaw, yawAlign, angleTargetYaw | yaw, yaw_min, YawAngle |
| roll | rollAlign, angleTargetRoll | roll, roll_min, RollAngleRef |
| eYaw | attitudeYaw | error_yaw, accuracy_yaw, yaw |

### 46

Seen in contact (CoT), CELLULAR_STATUS (MAVLink)

| CoT | MSP | MAVLink |
|---|---|---|
| freq | band, bandChanOrFreq | band_number, frequency2, tx_frame_rate |
| phone |  | bank, mcc, enable_pin |
| modulation | band | band_str, band_frequency, carrier_freq |

### 47

Seen in ADAP_TUNING (MAVLink), MSP2_INAV_PROGRAMMING_PID (MSP), MSP2_INAV_SET_PROGRAMMING_PID (MSP), MSP2_PID (MSP), MSP2_SET_PID (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | gainP, P | P, f |
|  | gainFF, FF | D, theta_dot |
|  | gainD, D | f_dot |

### 48

Seen in AUTOPILOT_VERSION (MAVLink), UAVCAN_NODE_INFO (MAVLink), MSP_API_VERSION (MSP), MSP_FC_VERSION (MSP), MSP_IDENT (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | mspProtocolVersion, simulatorVersion, version | min_version, os_sw_version, sw_version_major |
|  | apiVersionMajor, mixerMode, fcVariantIdentifier | vendor_id |
|  | apiVersionMinor, fcVersionMinor, MultiWii version | middleware_sw_version, hw_version_minor |

### 49

Seen in point (CoT), ADSB_VEHICLE (MAVLink), HIGH_LATENCY2 (MAVLink), WATER_DEPTH (MAVLink), MSP2_SENSOR_GPS (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| lon | longitude, lonTarget, poiLongitude | lon, lng, longitude |
| lat | latitude, latTarget, poiLatitude | lat, latitude, lat_int |
| hae | gpsAlt, mslAltitude | alt, altitude, relative_alt |
| le |  | eph |

### 50

Seen in EFI_STATUS (MAVLink), ILLUMINATOR_STATUS (MAVLink), LOWEHEISER_GOV_EFI (MAVLink), MSP2_INAV_QUERY_OUTPUT_ASSIGNMENT (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | failsafeRecoveryDelay, timerCount | runtime, last_recovery, spark_dwell_time |
|  | timerId, timerIndex | injection_time, efi_pw, max_strobe_period |
|  | functionIndex | generator_temperature, generator_temp |

### 51

Seen in TARGET_SET_COORD (MAVLink), MSP2_INAV_GEOZONE (MSP), MSP2_INAV_GEOZONE_VERTEX (MSP), MSP2_INAV_SET_GEOZONE (MSP), MSP2_INAV_SET_GEOZONE_VERTEX (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| ce, minor | shape, radius | cep_desired, cep_expected, radius |
|  | geozoneIndex | time_start |
|  | type | time_end |

### 52

Seen in MLRS_RADIO_LINK_INFORMATION (MAVLink), MSP_RX_CONFIG (MSP), MSP_SET_RX_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | spektrumSatBind | tx_session_pending, remnoise, SATCOM_status |
|  | receiverType | rtk_receiver_id, rx_rssi2, rx_receive_sensitivity |
|  | rxMaxUsec | rx_ser_data_rate |

### 53

Seen in ellipse (CoT), FIGURE_EIGHT_EXECUTION_STATUS (MAVLink)

| CoT | MSP | MAVLink |
|---|---|---|
| ce, minor | shape, radius | cep_desired, cep_expected, radius |
| angle | axisRatio | orientation, position, r |
| major |  | radius, major_radius, completion_mask |

### 54

Seen in CANFD_FRAME (MAVLink), CAN_FILTER_MODIFY (MAVLink), CAN_FRAME (MAVLink), MSP_SET_FILTER_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | channelCount, bfCompatGyroNotch2Hz | payload, packet_buf, data |
|  | bfCompatGyroNotch2Cutoff | id, autocontinue, size |
|  | legacyGyroStage2LpfHz | len, num_ids |

### 55

Seen in EKF_EXT (MAVLink), HIGH_LATENCY2 (MAVLink), MSP2_INAV_WIND (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | airspeed, variometer, windSpeed | airspeed, vert_accuracy, WindZ |
|  | flags | var_vert, Windspeed, speed_z |
|  | windAngle | direction, WindDir, wind_heading |

### 56

Seen in SERIAL_CONTROL (MAVLink), MSP2_COMMON_SERIAL_CONFIG (MSP), MSP2_COMMON_SET_SERIAL_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | featureMask, functionMask, configuredMaskLow | flags, base_mode, fault_flags |
|  | serialRxProvider, identifier, blackboxDevice | busname, device, connection_type |
|  | peripheralBaudIndex | baudrate |

### 57

Seen in ESC_INFO (MAVLink), MSP2_INAV_ESC_SRXL2_STATUS (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | status, connected, escRpm | rpm, info, current |
|  | motorCount, motorOutputs, motorValues | index, esc_index |
|  | portCount | frame_count, count, msg_count |

### 58

Seen in MANUAL_CONTROL (MAVLink), MSP_SIMULATOR (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | manualRollRate, overrideMask, bodyRateX | rollspeed, body_roll_rate, vel_roll |
|  | featureMask, functionMask, configuredMaskLow | flags, base_mode, fault_flags |
|  | extFlags | aux5 |

### 59

Seen in GENERATOR_STATUS (MAVLink), LOWEHEISER_GOV_EFI (MAVLink), MSP_FAILSAFE_CONFIG (MSP), MSP_SET_FAILSAFE_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | useGPSVelNED, legacyKillSwitch | flags, status |
| stale | failsafeDelay, brakingBoostTimeout | time_until_maintenance, until_maintenance, mission_end |
|  | failsafeRecoveryDelay, timerCount | runtime, last_recovery, spark_dwell_time |

### 60

Seen in event (CoT), EVENT (MAVLink)

| CoT | MSP | MAVLink |
|---|---|---|
| access | operation, visibilityType | operation, authorization, event_id |
| time | timerAlarm | last_heartbeat, event_time_boot_ms, tc1 |
| uid | uid2 | id, destination_system |

### 61

Seen in ILLUMINATOR_STATUS (MAVLink), LED_STRIP_CONFIG (MAVLink), LED_STRIP_STATE (MAVLink), MSP_LED_STRIP_MODECOLOR (MSP), MSP_SET_LED_STRIP_MODECOLOR (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | legacyLedConfig, ledConfig, directionOrSpecialIndex | length, instance, enable |
|  | value, ledIndex, colorIndex | index, brightness |
|  | modeIndex | LED_status, pwr_brd_led_status, pattern |

### 62

Seen in OSD_PARAM_CONFIG (MAVLink), MSP2_INAV_OSD_LAYOUTS (MSP), MSP2_INAV_OSD_PREFERENCES (MSP), MSP2_INAV_OSD_SET_PREFERENCES (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| dsn | itemIndex, elementIndex, rightSidebarScroll | osd_index |
|  | units, itemCount, maxTextLength | increment, last_page_index, single_message_size |
|  | layoutIndex, leftSidebarScroll | osd_screen |

### 63

Seen in RC_CHANNELS (MAVLink), RC_CHANNELS_OVERRIDE (MAVLink), MSP_RX_CONFIG (MSP), MSP_SET_RX_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | rangeEndStep, midRc, channelData | channels, chan16_raw |
|  | rssiChannel, minCheck | chan18_raw |
|  | maxCheck | chan6_raw, chan6_scaled |

### 64

Seen in track (CoT), CONTROL_SYSTEM_STATE (MAVLink)

| CoT | MSP | MAVLink |
|---|---|---|
| eSpeed | hVelAccuracy | vel_acc, vel_variance, vel_std |
| speed | velX, speed | vx, vel, x_vel |
| eSlope |  | std_dev_vert, epv, pos_vert_variance |

### 65

Seen in MOTION_PLATFORM_STATE (MAVLink), MSP_SIMULATOR (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | manualRollRate, overrideMask, bodyRateX | rollspeed, body_roll_rate, vel_roll |
|  | stabilizedYaw | yaw, pos_yaw, platform_setpoint_yaw |
| opex | debugFlags | mode |

### 66

Seen in GPS2_RAW (MAVLink), GPS_INPUT (MAVLink), GPS_RAW_INT (MAVLink), MSP_POSITION_ESTIMATION_CONFIG (MSP), MSP_SET_POSITION_ESTIMATION_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | weightXYGPSP, eph, hPosAccuracy | h_acc, horiz_accuracy, horizontal_accuracy |
|  | weightXYGPSV, gpsVelD | epv, vdop, vz |
|  | weightZGPSP, errors | hdg_acc, system_errors |

### 67

Seen in CELLULAR_STATUS (MAVLink), MSP2_COMMON_SERIAL_CONFIG (MSP), MSP2_COMMON_SET_SERIAL_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | gpsSbasMode, gpsBaudIndex, timeouts | rtk_rate, gsm_modem_type, status |
|  | mspBaudIndex, blackboxRateDenom | bitrate, rx_rate, req_message_rate |
|  | telemetryBaudIndex | tx_rate, tx_used_ser_bandwidth, tx_LQ_ser |

### 68

Seen in MOTION_PLATFORM_STATE (MAVLink), MSP2_INAV_RATE_PROFILE (MSP), MSP2_INAV_SET_RATE_PROFILE (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | manualRollRate, overrideMask, bodyRateX | rollspeed, body_roll_rate, vel_roll |
|  | manualYawRate | yaw_rate, vel_yaw, body_yaw_rate |
|  | manualRcYawExpo | acc_yaw, effect_setpoint_yaw |

### 69

Seen in MANUAL_CONTROL (MAVLink), MSP2_INAV_SET_MIXER (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | motorDirectionInverted | thrust, controls, uRud |
|  | inputSource, appliedMixerPreset, mixerMode | type4, aux1, input_1 |
|  | reserved1, legacyMinThrottle, reserved3 | target |

### 70

Seen in GLOBAL_POSITION_INT_COV (MAVLink), UTM_GLOBAL_POSITION (MAVLink), MSP_RAW_GPS (MSP), MSP_SET_RAW_GPS (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| lon | longitude, lonTarget, poiLongitude | lon, lng, longitude |
| lat | latitude, latTarget, poiLatitude | lat, latitude, lat_int |
|  | altitude, isSeaLevelRef, altitudeDatum | alt_ellipsoid, alt, operator_altitude_geo |
|  | speed, gpsSpeed | vx, vel, groundspeed |

### 71

Seen in GIMBAL_DEVICE_INFORMATION (MAVLink), GIMBAL_MANAGER_INFORMATION (MAVLink), STORM32_GIMBAL_MANAGER_INFORMATION (MAVLink), MSP_FW_CONFIG (MSP), MSP_SET_FW_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| pitch | pitchAlign, maxDiveAngle, failsafeFWPitchAngle | pitch, pitch_min, platform_setpoint_pitch |
|  | mcMaxBankAngle, maxBankAngle, brakingBankAngle | yaw_max, max1 |
|  | maxClimbAngle | pitch_max |

### 72

Seen in AIRSPEED (MAVLink), HIGHRES_IMU (MAVLink), HIL_OPTICAL_FLOW (MAVLink), HIL_SENSOR (MAVLink), OPTICAL_FLOW_RAD (MAVLink), WATER_DEPTH (MAVLink), MSP2_INAV_SET_TEMP_SENSOR_CONFIG (MSP), MSP2_INAV_TEMP_SENSOR_CONFIG (MSP), and 2 more

| CoT | MSP | MAVLink |
|---|---|---|
|  | temp, imuTempMaxAlarm, alarmMax | temperature, temperature_air, TempAmbient |
|  | instance, address | id, sensor_id |
|  | diffPressurePa | diff_pressure, press_diff, raw_press |

### 73

Seen in OSD_PARAM_CONFIG (MAVLink), MSP2_INAV_CUSTOM_OSD_ELEMENT (MSP), MSP2_INAV_SET_CUSTOM_OSD_ELEMENTS (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | operandAValue, craftName, settingIdentifier | param_id, hw_unique_id, uid |
| type | operandBType, partType, setpointType | config_type, bustype, munition_type |
| dsn | itemIndex, elementIndex, rightSidebarScroll | osd_index |

### 74

Seen in PARAM_EXT_VALUE (MAVLink), PARAM_MAP_RC (MAVLink), PARAM_VALUE (MAVLink), MSP2_COMMON_SETTING_INFO (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | operandAValue, craftName, settingIdentifier | param_id, hw_unique_id, uid |
|  | adjustmentFunction, section, value | param_value, extra_value, value |
|  | adjustmentIndex, address, poiIndex | param_index, param_index_first |

### 75

Seen in EVENT (MAVLink), MSP2_INAV_LOGIC_CONDITIONS_SINGLE (MSP), MSP2_INAV_SET_LOGIC_CONDITIONS (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | operandAValue, craftName, settingIdentifier | param_id, hw_unique_id, uid |
|  | conditionId, conditionIndex, conditionValues | sequence, id, seqno |
| access | operation, visibilityType | operation, authorization, event_id |

### 76

Seen in GIMBAL_MANAGER_SET_MANUAL_CONTROL (MAVLink), GIMBAL_MANAGER_SET_PITCHYAW (MAVLink), MSP_FAILSAFE_CONFIG (MSP), MSP_SET_FAILSAFE_CONFIG (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
| pitch | pitchAlign, maxDiveAngle, failsafeFWPitchAngle | pitch, pitch_min, platform_setpoint_pitch |
|  | failsafeFWYawRate, yawRate, stabYawRate | ygyro, yawspeed, angular_velocity_y |
|  | rthClimbIgnoreEmerg, failsafeStickThreshold | flags, manager_flags, manager_cap_flags |

### 77

Seen in HIGHRES_IMU (MAVLink), HIL_SENSOR (MAVLink), MSP2_SENSOR_BAROMETER (MSP)

| CoT | MSP | MAVLink |
|---|---|---|
|  | timeMs, min, last_seen_ms | time_usec, timestamp, usec |
|  | temp, imuTempMaxAlarm, alarmMax | temperature, temperature_air, TempAmbient |
|  | pressurePa | press_abs, abs_pressure |

## Things in all three

| CoT | MSP | MAVLink |
|---|---|---|
| start | millis, uptimeSeconds, timeNs | time_boot_ms, timestamp, time_usec |
| lon | longitude, lonTarget, poiLongitude | lon, lng, longitude |
| lat | latitude, latTarget, poiLatitude | lat, latitude, lat_int |
| pitch | pitchAlign, maxDiveAngle, failsafeFWPitchAngle | pitch, pitch_min, platform_setpoint_pitch |
| yaw | yaw, yawAlign, angleTargetYaw | yaw, yaw_min, YawAngle |
| hae | gpsAlt, mslAltitude | alt, altitude, relative_alt |
| range | distanceToHome, distanceMm | distance, range, current_distance |
| qos | dynamicThrottlePID, failsafeThrottleLowDelay, throttlePercent | throttle, throttle_position, efi_tps |
| time | seconds, buildTime, flightTimeSeconds | utc_time, mission_next_item, takeoff_time_utc |
| roll | rollAlign, angleTargetRoll | roll, roll_min, RollAngleRef |
| roll | pitchToThrottle, manualPitchRate, imuPitch | pitchspeed, body_pitch_rate, pitch |
| type | missionValid | mission_type, mission_checksum, mission_id |
| course | directionToHome, trueYaw | yaw, hdg, direction |
| type | operandBType, partType, setpointType | config_type, bustype, munition_type |
| north | magDeclination, magAlign, magHardware | direction_x, old_orientation, mag_declination |
| wilcoby | bfCompatFpvCamAngle | rx_session_pending, data, response |
| dsn | itemIndex, elementIndex, rightSidebarScroll | osd_index |
| access | operation, visibilityType | operation, authorization, event_id |
| eSpeed | hVelAccuracy | vel_acc, vel_variance, vel_std |
| ce, minor | shape, radius | cep_desired, cep_expected, radius |
| mimecsv, mime | platformType, vtxDeviceType | type, storage_usage, storage |
| authority | service_id | request_id |
| model | label | temperature_press_diff, rpm1, index |
| speed | velX, speed | vx, vel, x_vel |
| type | emitterType | type, uri_type, ua_type |
| time | timerAlarm | last_heartbeat, event_time_boot_ms, tc1 |
| analysis | blackboxSupported, blackboxDevice, commCapabilities | available_capacity, mods_enabled, ram_total |
| closed | vertexCount, vertexId, maxWaypoints | valid_points, count |
| ePitch | pitchRate, stabPitchRate, pitchWeight | accuracy_pitch, pitch |
| callsign | callsign | bus, callsign |
| stale | failsafeDelay, brakingBoostTimeout | time_until_maintenance, until_maintenance, mission_end |
| bands | rcMap, rcChannels, channelCount | numBands, chancount, count |
| notify | health, accepted, state | health, error_code, onboard_control_sensors_health_extended |
| type | type, rangefinderHardware, rangefinderStatus | sensor_type, type |
| yaw | speed, rateTargetRoll | turn_rate, SRate, demanded_rate_x |
| relation | sublinkID | type, flags, gsm_link_type |
| uid, to | uid1 | uid2, id_type, messages |
| eRoll | rollRate, stabRollRate, stabilizedRoll | accuracy_roll |
| url | validLink, linkQuality | uri, id, match_media_url |
| eYaw | attitudeYaw | error_yaw, accuracy_yaw, yaw |
| freq | band, bandChanOrFreq | band_number, frequency2, tx_frame_rate |
| uid | uid2 | id, destination_system |
| size | totalSize, totalSpaceKB | total_capacity, storage_total, size |
| azimuth | magZeroZ | mag_ofs_z, CompensationZ, ofs_z |
| angle | axisRatio | orientation, position, r |
| level | powerCount, powerLevelIndex | stage |
| modulation | band | band_str, band_frequency, carrier_freq |
| opex | debugFlags | mode |
| source | reserved1, pidNamesString | enabled_extensions |
| pitch | bodyRateY | vel_pitch |
| priority | reserved4 | cpu_cores |
