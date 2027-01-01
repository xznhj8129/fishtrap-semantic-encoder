# MSP to MAVLink, by meaning

Made by a machine that never saw the names. **Many of these are wrong, and nobody has checked them.**

*Sure* says how close two descriptions are. 1 is the same.

71 of 247 messages have at least 3 fields that pair off, the most paired first.

## MSP2_SENSOR_GPS = GPS_INPUT

Then HIL_GPS, GPS2_RAW.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| gpsWeek |  | time_week |  | 0.90 |
| fixType | Enum | fix_type |  | 0.74 |
| latitude | deg * 1e7 | lat | degE7 | 0.73 |
| longitude | deg * 1e7 | lon | degE7 | 0.70 |
| satellitesInView | Count | satellites_visible |  | 0.68 |
| nedVelEast | cm/s | ve | m/s | 0.66 |
| nedVelNorth | cm/s | vn | m/s | 0.66 |
| nedVelDown | cm/s | vd | m/s | 0.64 |
| vPosAccuracy | mm | vert_accuracy | m | 0.55 |
| hPosAccuracy | mm | horiz_accuracy | m | 0.54 |
| instance |  | gps_id |  | 0.52 |
| trueYaw | deg * 100 | yaw | cdeg | 0.52 |
| mslAltitude | cm | alt | m | 0.50 |
| msTOW | ms | time_week_ms | ms | 0.50 |
| hVelAccuracy | cm/s | speed_accuracy | m/s | 0.42 |
| hour |  | time_usec | us | 0.35 |

Only in MSP: hdop, groundCourse, year, month, day, min, sec

Only in MAVLink: ignore_flags, hdop, vdop

## MSP_SIMULATOR = HIL_STATE

Then HIL_STATE_QUATERNION, HIL_GPS.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| attitudeYaw |  | yaw | rad | 0.62 |
| stabilizedRoll |  | roll | rad | 0.56 |
| airspeed |  | vz | cm/s | 0.52 |
| stabilizedYaw |  | yawspeed | rad/s | 0.48 |
| gpsSpeed |  | vx | cm/s | 0.48 |
| imuRoll |  | rollspeed | rad/s | 0.48 |
| imuPitch |  | pitchspeed | rad/s | 0.46 |
| attitudePitch |  | pitch | rad | 0.45 |
| gpsVelN |  | vy | cm/s | 0.39 |
| gpsAlt |  | alt | mm | 0.37 |
| gpsLon |  | lon | degE7 | 0.36 |
| gpsLat |  | lat | degE7 | 0.36 |

Only in MSP: simulatorVersion, simulatorFlags_t, gpsFixType, gpsNumSat, gpsCourse, gpsVelE, gpsVelD, imuYaw, accX, accY, accZ, gyroX, gyroY, gyroZ, magX, magY, magZ, vbat, extFlags, stabilizedPitch, stabilizedThrottle, debugFlags, debugValue, attitudeRoll, osdHeader, osdRows, osdCols, osdStartY, osdStartX, osdRleData

Only in MAVLink: time_usec, xacc, yacc, zacc

## MSP_RAW_IMU = SENSOR_OFFSETS

Then RAW_IMU, SET_MAG_OFFSETS.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| magZ | Raw units | mag_ofs_z |  | 0.70 |
| magY | Raw units | mag_ofs_y |  | 0.69 |
| magX | Raw units | mag_ofs_x |  | 0.65 |
| accZ | ~1/512 G | accel_cal_z |  | 0.60 |
| accY | ~1/512 G | accel_cal_y |  | 0.59 |
| gyroY | deg/s | gyro_cal_y |  | 0.59 |
| gyroZ | deg/s | gyro_cal_z |  | 0.57 |
| accX | ~1/512 G | accel_cal_x |  | 0.55 |
| gyroX | deg/s | gyro_cal_x |  | 0.55 |

Only in MSP: nothing

Only in MAVLink: mag_declination, raw_press, raw_temp

## MSP_CALIBRATION_DATA = SENSOR_OFFSETS

Then SET_MAG_OFFSETS, RAW_IMU.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| magZeroZ | Raw ADC | mag_ofs_z |  | 0.76 |
| magZeroY | Raw ADC | mag_ofs_y |  | 0.73 |
| magZeroX | Raw ADC | mag_ofs_x |  | 0.72 |
| accZeroY | Raw ADC | accel_cal_y |  | 0.60 |
| accZeroX | Raw ADC | accel_cal_x |  | 0.55 |
| accGainZ | Raw ADC | accel_cal_z |  | 0.54 |
| accZeroZ | Raw ADC | gyro_cal_z |  | 0.44 |
| accGainY | Raw ADC | gyro_cal_y |  | 0.42 |
| accGainX | Raw ADC | gyro_cal_x |  | 0.35 |

Only in MSP: accCalibAxisFlags, opflowScale, magGainX, magGainY, magGainZ

Only in MAVLink: mag_declination, raw_press, raw_temp

## MSP_RAW_GPS = GPS2_RAW

Then GPS_RAW_INT, GPS_INPUT.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| hdop | HDOP * 100 | eph |  | 0.77 |
| numSat | Count | dgps_numch |  | 0.74 |
| fixType | Enum | fix_type |  | 0.71 |
| longitude | deg * 1e7 | lon | degE7 | 0.68 |
| latitude | deg * 1e7 | lat | degE7 | 0.64 |
| speed | cm/s | vel | cm/s | 0.62 |
| altitude | cm | alt_ellipsoid | mm | 0.61 |

Only in MSP: groundCourse

Only in MAVLink: time_usec, alt, epv, cog, satellites_visible, dgps_age, yaw, h_acc, v_acc, vel_acc, hdg_acc

## MSP_SET_CALIBRATION_DATA = SENSOR_OFFSETS

Then SET_MAG_OFFSETS, RAW_IMU.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| accZeroX | Raw ADC | accel_cal_x |  | 0.58 |
| accZeroY | Raw ADC | accel_cal_y |  | 0.58 |
| accZeroZ | Raw ADC | accel_cal_z |  | 0.52 |
| magZeroZ | Raw ADC | mag_ofs_z |  | 0.49 |
| magZeroY | Raw ADC | mag_ofs_y |  | 0.48 |
| magZeroX | Raw ADC | mag_ofs_x |  | 0.47 |
| accGainY | Raw ADC | gyro_cal_y |  | 0.43 |
| accGainX | Raw ADC | gyro_cal_x |  | 0.37 |
| accGainZ | Raw ADC | gyro_cal_z |  | 0.35 |

Only in MSP: opflowScale, magGainX, magGainY, magGainZ

Only in MAVLink: mag_declination, raw_press, raw_temp

## MSP2_ADSB_VEHICLE = ADSB_VEHICLE

Then UAVIONIX_ADSB_OUT_CFG, GLOBAL_POSITION_INT.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| icao |  | ICAO_address |  | 0.62 |
| emitterType |  | emitter_type |  | 0.58 |
| horVelocity | cm/s | hor_velocity | cm/s | 0.55 |
| callsign |  | callsign |  | 0.50 |
| alt | cm | altitude | mm | 0.49 |
| lon | 1e-7 deg | lon | degE7 | 0.48 |
| tslc | s | tslc | s | 0.47 |
| lat | 1e-7 deg | lat | degE7 | 0.41 |

Only in MSP: index, heading, ttl

Only in MAVLink: altitude_type, heading, ver_velocity, flags, squawk

## MSP2_INAV_LOCAL_TARGET = CONTROL_SYSTEM_STATE

Then POSITION_TARGET_LOCAL_NED, SET_POSITION_TARGET_LOCAL_NED.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| velZ | cm/s | z_vel | m/s | 0.64 |
| posZ | cm | z_pos | m | 0.63 |
| posX | cm | x_pos | m | 0.63 |
| velY | cm/s | y_vel | m/s | 0.62 |
| velX | cm/s | x_vel | m/s | 0.58 |
| posY | cm | y_pos | m | 0.57 |
| yaw | centi-degrees | yaw_rate | rad/s | 0.41 |

Only in MSP: climbRate

Only in MAVLink: time_usec, x_acc, y_acc, z_acc, airspeed, vel_variance, pos_variance, q, roll_rate, pitch_rate

## MSP_GPSSTATISTICS = GPS_INPUT

Then GPS2_RAW, GPS_RAW_INT.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| hdop | HDOP * 100 | hdop |  | 0.76 |
| epv | cm | vert_accuracy | m | 0.62 |
| eph | cm | horiz_accuracy | m | 0.61 |
| lastMessageDt | ms | time_week_ms | ms | 0.58 |
| timeouts | Count | gps_id |  | 0.39 |
| packetCount | Count | time_week |  | 0.38 |
| errors | Count | satellites_visible |  | 0.34 |
| hwVersion |  | fix_type |  | 0.33 |

Only in MSP: nothing

Only in MAVLink: time_usec, ignore_flags, lat, lon, alt, vdop, vn, ve, vd, speed_accuracy, yaw

## MSP_BATTERY_STATE = BATTERY_STATUS_V2

Then BATTERY_STATUS, BATTERY_INFO.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| vbatScaled | 0.1V | voltage | V | 0.70 |
| batteryState | Enum | state_of_charge | % | 0.67 |
| mAhDrawn | mAh | capacity_consumed | Ah | 0.58 |
| vbatActual | 0.01V | temperature | cdegC | 0.56 |
| cellCount | Count | id |  | 0.50 |
| capacity | mAh | capacity_remaining | Ah | 0.49 |
| amperage | 0.01A | current | A | 0.44 |

Only in MSP: nothing

Only in MAVLink: status_flags

## MSP2_INAV_ANALOG = BATTERY_STATUS_V2

Then SENS_BATMON, BATTERY_STATUS.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| vbat | 0.01V | voltage | V | 0.70 |
| percentageRemaining | % | state_of_charge | % | 0.62 |
| remainingCapacity | Capacity unit (`batteryMetersConfig()->capacity_unit`) | capacity_remaining | Ah | 0.61 |
| batteryFlags | Bitmask | temperature | cdegC | 0.59 |
| mAhDrawn | mAh | capacity_consumed | Ah | 0.58 |
| amperage | 0.01A | current | A | 0.44 |
| powerDraw | 0.01W | id |  | 0.35 |

Only in MSP: mWhDrawn, rssi

Only in MAVLink: status_flags

## MSP2_ADSB_VEHICLE_LIST = ADSB_VEHICLE

Then UAVIONIX_ADSB_OUT_CFG, CAMERA_TRACKING_GEO_STATUS.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| emitterType |  | emitter_type |  | 0.67 |
| icao |  | ICAO_address |  | 0.65 |
| tslc | s | tslc | s | 0.59 |
| alt | cm | altitude | mm | 0.51 |
| callsign |  | callsign |  | 0.46 |
| lat | 1e-7 deg | lat | degE7 | 0.45 |
| lon | 1e-7 deg | lon | degE7 | 0.44 |

Only in MSP: maxVehicles, callsignLength, totalVehicleMsgs, totalHeartbeatMsgs, headingDeg, ttl

Only in MAVLink: altitude_type, heading, hor_velocity, ver_velocity, flags, squawk

## MSP2_INAV_MISC = BATTERY_STATUS_V2

Then BATTERY_INFO, SMART_BATTERY_INFO.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| vbatSource | Enum | voltage | V | 0.63 |
| vbatMinCell | 0.01V | current | A | 0.60 |
| capacityUnit | Enum | state_of_charge | % | 0.58 |
| vbatMaxCell | 0.01V | temperature | cdegC | 0.52 |
| capacityValue | mAh/mWh | id |  | 0.48 |
| capacityCritical | mAh/mWh | capacity_remaining | Ah | 0.45 |
| vbatWarningCell | 0.01V | capacity_consumed | Ah | 0.42 |

Only in MSP: midRc, legacyMinThrottle, maxThrottle, minCommand, failsafeThrottle, gpsType, legacyGpsBaud, gpsSbasMode, rssiChannel, magDeclination, vbatScale, cellCount, vbatCellDetect, capacityWarning

Only in MAVLink: status_flags

## MSP2_INAV_BATTERY_CONFIG = BATTERY_STATUS_V2

Then BATTERY_INFO, SMART_BATTERY_INFO.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| vbatSource | Enum | voltage | V | 0.68 |
| capacityUnit | Enum | state_of_charge | % | 0.58 |
| vbatMinCell | 0.01V | current | A | 0.56 |
| vbatMaxCell | 0.01V | temperature | cdegC | 0.52 |
| capacityValue | mAh/mWh | id |  | 0.48 |
| capacityCritical | mAh/mWh | capacity_remaining | Ah | 0.45 |
| currentOffset | mV | capacity_consumed | Ah | 0.32 |

Only in MSP: vbatScale, cellCount, vbatCellDetect, vbatWarningCell, currentScale, capacityWarning

Only in MAVLink: status_flags

## MSP2_INAV_SET_MISC = BATTERY_INFO

Then SMART_BATTERY_INFO, RC_CHANNELS_OVERRIDE.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| vbatSource | Enum | nominal_voltage | V | 0.58 |
| vbatMaxCell | 0.01V | charging_maximum_voltage | V | 0.58 |
| capacityUnit | Enum | full_charge_capacity | Ah | 0.57 |
| vbatMinCell | 0.01V | resting_minimum_voltage | V | 0.56 |
| vbatWarningCell | 0.01V | charging_minimum_voltage | V | 0.42 |
| vbatCellDetect | 0.01V | discharge_minimum_voltage | V | 0.39 |
| cellCount | Count | cells_in_series |  | 0.38 |

Only in MSP: midRc, legacyMinThrottle, legacyMaxThrottle, minCommand, failsafeThrottle, gpsType, legacyGpsBaud, gpsSbasMode, rssiChannel, magDeclination, vbatScale, capacityValue, capacityWarning, capacityCritical

Only in MAVLink: id, battery_function, type, state_of_health, cycle_count, weight, charging_maximum_current, discharge_maximum_current, discharge_maximum_burst_current, design_capacity, manufacture_date, serial_number, name

## MSP2_INAV_SET_BATTERY_CONFIG = BATTERY_INFO

Then SMART_BATTERY_INFO, BATTERY_STATUS_V2.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| vbatSource | Enum | nominal_voltage | V | 0.58 |
| vbatMaxCell | 0.01V | charging_maximum_voltage | V | 0.58 |
| capacityUnit | Enum | full_charge_capacity | Ah | 0.57 |
| vbatMinCell | 0.01V | resting_minimum_voltage | V | 0.56 |
| vbatWarningCell | 0.01V | charging_minimum_voltage | V | 0.42 |
| vbatCellDetect | 0.01V | discharge_minimum_voltage | V | 0.39 |
| cellCount | Count | cells_in_series |  | 0.38 |

Only in MSP: vbatScale, currentOffset, currentScale, capacityValue, capacityWarning, capacityCritical

Only in MAVLink: id, battery_function, type, state_of_health, cycle_count, weight, charging_maximum_current, discharge_maximum_current, discharge_maximum_burst_current, design_capacity, manufacture_date, serial_number, name

## MSP2_INAV_FULL_LOCAL_POSE = VISION_POSITION_ESTIMATE

Then CONTROL_SYSTEM_STATE, GLOBAL_VISION_POSITION_ESTIMATE.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| roll | deci-degrees | roll | rad | 0.78 |
| pitch | deci-degrees | pitch | rad | 0.75 |
| yaw | deci-degrees | yaw | rad | 0.69 |
| localPositionEast | cm | y | m | 0.42 |
| localPositionNorth | cm | x | m | 0.41 |
| localPositionUp | cm | z | m | 0.40 |

Only in MSP: localVelocityNorth, localVelocityEast, localVelocityUp

Only in MAVLink: usec, covariance, reset_counter

## MSP_SET_WP = MISSION_ITEM_INT

Then MISSION_ITEM, SET_GPS_GLOBAL_ORIGIN.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| action | Enum | command |  | 0.64 |
| waypointIndex | Index | frame |  | 0.64 |
| flag | Bitmask | seq |  | 0.53 |
| latitude | deg * 1e7 | x |  | 0.40 |
| param3 | Varies | param3 |  | 0.40 |
| param2 | Varies | param2 |  | 0.38 |
| param1 | Varies | param1 |  | 0.34 |

Only in MSP: longitude, altitude

Only in MAVLink: current, autocontinue, param4, y, z, mission_type

## MSP2_INAV_DRONECAN_NODES = UAVCAN_NODE_STATUS

Then UAVCAN_NODE_INFO, AVSS_DRONE_OPERATION_MODE.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| vendor_status_code |  | vendor_specific_status_code |  | 0.72 |
| health |  | health |  | 0.69 |
| uptime_sec | s | uptime_sec | s | 0.67 |
| last_seen_ms | ms | time_usec | us | 0.48 |
| mode |  | mode |  | 0.31 |

Only in MSP: nodeCount, nodeID

Only in MAVLink: sub_mode

## MSP_SENSOR_STATUS = SYS_STATUS

Then SENS_POWER, UAVCAN_NODE_STATUS.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| rangefinderStatus | Enum | onboard_control_sensors_present |  | 0.46 |
| gyroStatus | Enum | onboard_control_sensors_enabled |  | 0.43 |
| magStatus | Enum | onboard_control_sensors_enabled_extended |  | 0.39 |
| accStatus | Enum | onboard_control_sensors_present_extended |  | 0.38 |
| overallHealth | Boolean | onboard_control_sensors_health |  | 0.35 |
| opflowStatus | Enum | onboard_control_sensors_health_extended |  | 0.34 |
| baroStatus | Enum | voltage_battery | mV | 0.33 |

Only in MSP: gpsStatus, pitotStatus

Only in MAVLink: load, current_battery, battery_remaining, drop_rate_comm, errors_comm, errors_count1, errors_count2, errors_count3, errors_count4

## MSP2_COMMON_SET_MSP_RC_LINK_STATS = MLRS_RADIO_LINK_STATS

Then GSM_LINK_STATUS, RADIO_STATUS.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| downlinkLQ | % | rx_LQ_rc | c% | 0.59 |
| rssiPercent | % | rx_rssi1 |  | 0.57 |
| uplinkRSSI_dBm | -dBm | tx_rssi1 |  | 0.54 |
| uplinkLQ | % | tx_LQ_ser | c% | 0.47 |
| uplinkSNR | dB | tx_snr2 |  | 0.46 |

Only in MSP: sublinkID, validLink

Only in MAVLink: flags, rx_LQ_ser, rx_snr1, tx_snr1, rx_rssi2, rx_snr2, tx_rssi2, frequency1, frequency2

## MSP_POSITION_ESTIMATION_CONFIG = HIL_GPS

Then GPS2_RAW, GPS_INPUT.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| weightXYGPSP | Weight * 100 | eph |  | 0.51 |
| weightXYGPSV | Weight * 100 | vn | cm/s | 0.50 |
| weightZGPSV | Weight * 100 | ve | cm/s | 0.45 |
| minSats | Count | satellites_visible |  | 0.40 |
| weightZGPSP | Weight * 100 | lon | degE7 | 0.37 |
| useGPSVelNED | Boolean | vel | cm/s | 0.35 |

Only in MSP: weightZBaroP

Only in MAVLink: time_usec, fix_type, lat, alt, epv, vd, cog, id, yaw

## MSP2_INAV_OPTICAL_FLOW = HIL_OPTICAL_FLOW

Then OPTICAL_FLOW_RAD, OPTICAL_FLOW.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| flowRateX | degrees/s | integrated_x | rad | 0.59 |
| quality | 0-255 | quality |  | 0.58 |
| flowRateY | degrees/s | distance | m | 0.45 |
| bodyRateX | degrees/s | integrated_xgyro | rad | 0.43 |
| bodyRateY | degrees/s | integrated_ygyro | rad | 0.39 |

Only in MSP: nothing

Only in MAVLink: time_usec, sensor_id, integration_time_us, integrated_y, integrated_zgyro, temperature, time_delta_distance_us

## MSP2_COMMON_SET_MSP_RC_INFO = MLRS_RADIO_LINK_INFORMATION

Then CELLULAR_STATUS, MLRS_RADIO_LINK_STATS.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| mode |  | mode_str |  | 0.62 |
| band |  | band_str |  | 0.49 |
| downlinkTxPower | mW | rx_power | dBm | 0.45 |
| uplinkTxPower | mW | tx_receive_sensitivity |  | 0.40 |
| sublinkID |  | type |  | 0.35 |

Only in MSP: nothing

Only in MAVLink: mode, tx_power, tx_frame_rate, rx_frame_rate, tx_ser_data_rate, rx_ser_data_rate, rx_receive_sensitivity

## MSP2_INAV_OSD_ALARMS = CAMERA_THERMAL_RANGE

Then SCALED_IMU, SCALED_IMU3.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| baroTempMaxAlarm | degrees C | max | degC | 0.55 |
| baroTempMinAlarm | degrees C | min | degC | 0.51 |
| imuTempMinAlarm | degrees C | min_point_x |  | 0.42 |
| imuTempMaxAlarm | degrees C | max_point_x |  | 0.38 |
| timerAlarm | seconds | time_boot_ms | ms | 0.36 |

Only in MSP: rssiAlarm, altAlarm, distAlarm, negAltAlarm, gForceAlarm, gForceAxisMinAlarm, gForceAxisMaxAlarm, currentAlarm, adsbWarnDistance, adsbAlertDistance

Only in MAVLink: stream_id, camera_device_id, max_point_y, min_point_y

## MSP2_INAV_FW_APPROACH = DEEPSTALL

Then UTM_GLOBAL_POSITION, OPEN_DRONE_ID_LOCATION.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| landAlt | cm | landing_lat | degE7 | 0.57 |
| isSeaLevelRef | Boolean | altitude | m | 0.47 |
| landHeading1 | degrees | path_lon | degE7 | 0.42 |
| approachAlt | cm | expected_travel_distance | m | 0.35 |
| landHeading2 | degrees | path_lat | degE7 | 0.34 |

Only in MSP: approachIndex, approachDirection

Only in MAVLink: landing_lon, arc_entry_lat, arc_entry_lon, cross_track_error, stage

## MSP2_INAV_TEMP_SENSOR_CONFIG = DISTANCE_SENSOR

Then AIRSPEED, CAMERA_THERMAL_RANGE.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| address |  | id |  | 0.68 |
| type |  | type |  | 0.55 |
| alarmMin | 0.1°C | min_distance | cm | 0.46 |
| alarmMax | 0.1°C | max_distance | cm | 0.45 |

Only in MSP: osdSymbol, label

Only in MAVLink: time_boot_ms, current_distance, orientation, covariance, horizontal_fov, vertical_fov, quaternion, signal_quality

## MSP2_SENSOR_AIRSPEED = AIRSPEED

Then SCALED_PRESSURE3, SCALED_PRESSURE2.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| temp | 0.01 deg C | temperature | cdegC | 0.87 |
| diffPressurePa | Pa | raw_press | hPa | 0.65 |
| instance |  | id |  | 0.56 |

Only in MSP: timeMs

Only in MAVLink: airspeed, flags

## MSP2_COMMON_SET_RADAR_POS = FENCE_POINT

Then RALLY_POINT, SET_GPS_GLOBAL_ORIGIN.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| longitude | deg * 1e7 | lng | deg | 0.83 |
| latitude | deg * 1e7 | lat | deg | 0.81 |
| poiIndex | Index | idx |  | 0.43 |

Only in MSP: state, altitude, heading, speed, linkQuality

Only in MAVLink: count

## MSP2_SENSOR_BAROMETER = SCALED_PRESSURE3

Then SCALED_PRESSURE2, SCALED_PRESSURE.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| pressurePa | Pa | press_abs | hPa | 0.98 |
| timeMs | ms | time_boot_ms | ms | 0.58 |
| temp | 0.01 deg C | temperature | cdegC | 0.45 |

Only in MSP: instance

Only in MAVLink: press_diff, temperature_press_diff

## MSP_ATTITUDE = ATTITUDE

Then AHRS2, GLOBAL_VISION_POSITION_ESTIMATE.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| pitch | deci-degrees | pitch | rad | 0.72 |
| roll | deci-degrees | roll | rad | 0.71 |
| yaw | degrees | yaw | rad | 0.58 |

Only in MSP: nothing

Only in MAVLink: time_boot_ms, rollspeed, pitchspeed, yawspeed

## MSP_SET_POSITION_ESTIMATION_CONFIG = TRAJECTORY_REPRESENTATION_WAYPOINTS

Then AIRSPEED_AUTOCAL, GNSS_INTEGRITY.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| weightZGPSV | Weight * 100 | vel_z | m/s | 0.45 |
| weightXYGPSP | Weight * 100 | pos_x | m | 0.38 |
| weightXYGPSV | Weight * 100 | vel_x | m/s | 0.37 |
| weightZBaroP | Weight * 100 | pos_z | m | 0.37 |
| weightZGPSP | Weight * 100 | acc_z | m/s/s | 0.34 |

Only in MSP: minSats, useGPSVelNED

Only in MAVLink: time_usec, valid_points, pos_y, vel_y, acc_x, acc_y, pos_yaw, vel_yaw, command

## MSP2_INAV_OSD_SET_ALARMS = CAMERA_THERMAL_RANGE

Then OSD_PARAM_CONFIG, OSD_PARAM_SHOW_CONFIG_REPLY.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| imuTempMaxAlarm | degrees C | max | degC | 0.39 |
| baroTempMaxAlarm | degrees C | max_point_y |  | 0.38 |
| baroTempMinAlarm | degrees C | min_point_y |  | 0.38 |
| imuTempMinAlarm | degrees C | min | degC | 0.37 |
| timerAlarm | seconds | time_boot_ms | ms | 0.36 |

Only in MSP: rssiAlarm, altAlarm, distAlarm, negAltAlarm, gForceAlarm, gForceAxisMinAlarm, gForceAxisMaxAlarm, currentAlarm

Only in MAVLink: stream_id, camera_device_id, max_point_x, min_point_x

## MSP_CURRENT_METER_CONFIG = BATTERY_STATUS_V2

Then SENS_POWER, BATTERY2.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| capacity | mAh (legacy) | capacity_remaining | Ah | 0.61 |
| scale | 0.1 mV/A | current | A | 0.49 |
| offset | mV | capacity_consumed | Ah | 0.41 |
| type | Enum | status_flags |  | 0.33 |

Only in MSP: nothing

Only in MAVLink: id, temperature, voltage, state_of_charge

## MSP_RC_TUNING = MANUAL_SETPOINT

Then ASLCTRL_DATA, ATTITUDE.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| yawRate |  | yaw | rad/s | 0.65 |
| pitchRate |  | pitch | rad/s | 0.58 |
| rollRate |  | roll | rad/s | 0.57 |

Only in MSP: legacyRcRate, rcExpo, dynamicThrottlePID, throttleMid, throttleExpo, tpaBreakpoint, rcYawExpo

Only in MAVLink: time_boot_ms, thrust, mode_switch, manual_override_switch

## MSP_ANALOG = BATTERY_STATUS_V2

Then BATTERY2, SENS_BATMON.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| vbat | 0.1V | voltage | V | 0.68 |
| mAhDrawn | mAh | state_of_charge | % | 0.62 |
| amperage | 0.01A | current | A | 0.49 |

Only in MSP: rssi

Only in MAVLink: id, temperature, capacity_consumed, capacity_remaining, status_flags

## MSP2_INAV_RATE_PROFILE = MANUAL_SETPOINT

Then ASLCTRL_DATA, ATTITUDE.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| stabYawRate |  | yaw | rad/s | 0.63 |
| manualPitchRate |  | pitch | rad/s | 0.59 |
| manualRollRate |  | roll | rad/s | 0.57 |

Only in MSP: throttleMid, throttleExpo, dynamicThrottlePID, tpaBreakpoint, stabRcExpo, stabRcYawExpo, stabRollRate, stabPitchRate, manualRcExpo, manualRcYawExpo, manualYawRate

Only in MAVLink: time_boot_ms, thrust, mode_switch, manual_override_switch

## MSP2_COMMON_SETTING_INFO = PARAM_EXT_VALUE

Then NAMED_VALUE_INT, MEMORY_VECT.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| settingIndex |  | param_index |  | 0.53 |
| profileCount |  | param_count |  | 0.41 |
| type |  | param_type |  | 0.41 |
| settingName |  | param_id |  | 0.38 |

Only in MSP: pgn, section, mode, minValue, maxValue, profileIndex, lookupNames, settingValue

Only in MAVLink: param_value

## MSP_SET_RC_TUNING = MANUAL_SETPOINT

Then GIMBAL_CONTROL, RADIO_CALIBRATION.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| yawRate |  | yaw | rad/s | 0.63 |
| rollRate |  | roll | rad/s | 0.55 |
| pitchRate |  | pitch | rad/s | 0.54 |

Only in MSP: legacyRcRate, rcExpo, dynamicThrottlePID, throttleMid, throttleExpo, tpaBreakpoint, rcYawExpo

Only in MAVLink: time_boot_ms, thrust, mode_switch, manual_override_switch

## MSP2_INAV_SET_RATE_PROFILE = MANUAL_SETPOINT

Then GIMBAL_CONTROL, GIMBAL_MANAGER_SET_MANUAL_CONTROL.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| stabYawRate |  | yaw | rad/s | 0.63 |
| stabRollRate |  | roll | rad/s | 0.55 |
| stabPitchRate |  | pitch | rad/s | 0.54 |

Only in MSP: throttleMid, throttleExpo, dynamicThrottlePID, tpaBreakpoint, stabRcExpo, stabRcYawExpo, manualRcExpo, manualRcYawExpo, manualRollRate, manualPitchRate, manualYawRate

Only in MAVLink: time_boot_ms, thrust, mode_switch, manual_override_switch

## MSP2_INAV_GET_LINK_STATS = MLRS_RADIO_LINK_STATS

Then GSM_LINK_STATUS, CELLULAR_STATUS.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| uplinkLQ | % | rx_LQ_rc | c% | 0.63 |
| uplinkSNR | dB | tx_snr2 |  | 0.54 |
| uplinkRSSI_dBm | -dBm | tx_rssi1 |  | 0.54 |

Only in MSP: nothing

Only in MAVLink: flags, rx_LQ_ser, rx_rssi1, rx_snr1, tx_LQ_ser, tx_snr1, rx_rssi2, rx_snr2, tx_rssi2, frequency1, frequency2

## MSP_SET_VOLTAGE_METER_CONFIG = SMART_BATTERY_INFO

Then BATTERY_INFO, BATTERY_STATUS.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| vbatMinCell | 0.1V | discharge_minimum_voltage | mV | 0.65 |
| vbatMaxCell | 0.1V | charging_maximum_voltage | mV | 0.58 |
| vbatWarningCell | 0.1V | charging_minimum_voltage | mV | 0.49 |

Only in MSP: vbatScale

Only in MAVLink: id, battery_function, type, capacity_full_specification, capacity_full, cycle_count, serial_number, device_name, weight, resting_minimum_voltage, cells_in_series, discharge_maximum_current, discharge_maximum_burst_current, manufacture_date

## MSP2_INAV_SET_FW_APPROACH = DEEPSTALL

Then OPEN_DRONE_ID_LOCATION, UTM_GLOBAL_POSITION.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| landAlt | cm | landing_lat | degE7 | 0.55 |
| landHeading1 | degrees | path_lat | degE7 | 0.43 |
| isSeaLevelRef | Boolean | altitude | m | 0.39 |
| approachAlt | cm | expected_travel_distance | m | 0.33 |

Only in MSP: approachIndex, approachDirection, landHeading2

Only in MAVLink: landing_lon, path_lon, arc_entry_lat, arc_entry_lon, cross_track_error, stage

## MSP_SET_MISC = PARAM_MAP_RC

Then SMART_BATTERY_INFO, BATTERY_INFO.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| rssiChannel | Index | param_index |  | 0.47 |
| vbatMinCell | 0.1V | param_value_min |  | 0.46 |
| vbatMaxCell | 0.1V | param_value_max |  | 0.45 |
| vbatScale | Scale / 10 | scale |  | 0.31 |

Only in MSP: midRc, minCommand, failsafeThrottle, gpsType, gpsSbasMode, magDeclination, vbatWarningCell

Only in MAVLink: param_id, parameter_rc_channel_index, param_value0

## MSP_BOARD_INFO = AUTOPILOT_VERSION

Then UAVCAN_NODE_INFO, COMPONENT_INFORMATION_BASIC.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| boardIdentifier |  | vendor_id |  | 0.59 |
| hardwareRevision |  | os_sw_version |  | 0.45 |
| commCapabilities | Bitmask | capabilities |  | 0.33 |
| osdSupport |  | board_version |  | 0.30 |

Only in MSP: targetNameLength, targetName

Only in MAVLink: flight_sw_version, middleware_sw_version, flight_custom_version, middleware_custom_version, os_custom_version, product_id, uid, uid2

## MSP_FC_VERSION = AUTOPILOT_VERSION

Then UAVCAN_NODE_INFO, COMPONENT_INFORMATION_BASIC.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| fcVersionMajor |  | flight_sw_version |  | 0.71 |
| fcVersionMinor |  | middleware_sw_version |  | 0.51 |
| fcVersionPatch |  | os_sw_version |  | 0.45 |

Only in MSP: nothing

Only in MAVLink: capabilities, board_version, flight_custom_version, middleware_custom_version, os_custom_version, vendor_id, product_id, uid, uid2

## MSP2_INAV_FLIGHT_AXIS_ANGLE_OVERRIDE = ATTITUDE

Then GIMBAL_MANAGER_SET_MANUAL_CONTROL, GIMBAL_MANAGER_SET_PITCHYAW.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| angleTargetYaw | deci-degrees | yaw | rad | 0.60 |
| angleTargetRoll | deci-degrees | roll | rad | 0.56 |
| angleTargetPitch | deci-degrees | pitch | rad | 0.50 |

Only in MSP: overrideMask

Only in MAVLink: time_boot_ms, rollspeed, pitchspeed, yawspeed

## MSP2_INAV_GEOZONE_VERTEX = FENCE_POINT

Then TERRAIN_CHECK, TARGET_SET_COORD.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| longitude | deg * 1e7 | lng | deg | 0.62 |
| latitude | deg * 1e7 | lat | deg | 0.57 |
| vertexId |  | idx |  | 0.47 |

Only in MSP: geozoneIndex, radius

Only in MAVLink: count

## MSP2_INAV_SET_LOCAL_TARGET = SET_POSITION_TARGET_LOCAL_NED

Then ATT_POS_MOCAP, POSITION_TARGET_LOCAL_NED.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| posX | cm | x | m | 0.60 |
| posZ | cm | z | m | 0.55 |
| posY | cm | vy | m/s | 0.51 |

Only in MSP: nothing

Only in MAVLink: time_boot_ms, coordinate_frame, type_mask, y, vx, vz, afx, afy, afz, yaw, yaw_rate

## MSP_NAV_POSHOLD = VFR_HUD

Then HIGH_LATENCY2, HIL_CONTROLS.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| maxManualClimbRate | cm/s | climb | m/s | 0.57 |
| maxManualSpeed | cm/s | groundspeed | m/s | 0.36 |
| userControlMode |  | heading | deg | 0.36 |
| mcHoverThrottle | PWM | throttle | % | 0.35 |

Only in MSP: maxAutoSpeed, maxAutoClimbRate, mcMaxBankAngle, mcAltHoldThrottleType

Only in MAVLink: airspeed, alt

## MSP_GPSSVINFO = HIL_GPS

Then GPS_RAW_INT, GPS2_RAW.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| hdopTensDigit |  | eph |  | 0.71 |
| hdopUnitsDigit |  | epv |  | 0.51 |
| numChannels |  | satellites_visible |  | 0.34 |

Only in MSP: protocolVersion, hdopHundredsDigit

Only in MAVLink: time_usec, fix_type, lat, lon, alt, vel, vn, ve, vd, cog, id, yaw

## MSP_FW_CONFIG = GIMBAL_MANAGER_INFORMATION

Then VFR_HUD, GIMBAL_MANAGER_SET_PITCHYAW.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| maxDiveAngle | degrees | pitch_min | rad | 0.59 |
| maxClimbAngle | degrees | pitch_max | rad | 0.58 |
| maxBankAngle | degrees | yaw_max | rad | 0.40 |

Only in MSP: cruiseThrottle, minThrottle, maxThrottle, pitchToThrottle, loiterRadius

Only in MAVLink: time_boot_ms, cap_flags, gimbal_device_id, roll_min, roll_max, yaw_min

## MSP_LED_STRIP_MODECOLOR = LED_STRIP_STATE

Then LED_STRIP_CONFIG, LED_CONTROL.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| modeIndex |  | following_flight_mode |  | 0.63 |
| directionOrSpecialIndex |  | index |  | 0.48 |
| colorIndex |  | colors |  | 0.45 |

Only in MSP: nothing

Only in MAVLink: length, id

## MSP2_INAV_SET_GEOZONE_VERTEX = FENCE_POINT

Then TARGET_SET_COORD, TERRAIN_CHECK.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| longitude | deg * 1e7 | lng | deg | 0.62 |
| latitude | deg * 1e7 | lat | deg | 0.57 |
| vertexId | Index | idx |  | 0.37 |

Only in MSP: geozoneIndex, radius

Only in MAVLink: count

## MSP_BOARD_ALIGNMENT = ATTITUDE

Then AHRS2, GIMBAL_MANAGER_SET_PITCHYAW.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| yawAlign | deci-degrees | yaw | rad | 0.56 |
| rollAlign | deci-degrees | roll | rad | 0.50 |
| pitchAlign | deci-degrees | pitch | rad | 0.48 |

Only in MSP: nothing

Only in MAVLink: time_boot_ms, rollspeed, pitchspeed, yawspeed

## MSP_SET_FAILSAFE_CONFIG = GIMBAL_MANAGER_SET_MANUAL_CONTROL

Then GIMBAL_MANAGER_SET_PITCHYAW, ATTITUDE.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| failsafeFWYawRate | deg/s | yaw_rate |  | 0.61 |
| failsafeFWPitchAngle | deci-degrees | pitch |  | 0.52 |
| failsafeFWRollAngle | deci-degrees | yaw |  | 0.39 |

Only in MSP: failsafeDelay, failsafeOffDelay, failsafeThrottle, legacyKillSwitch, failsafeThrottleLowDelay, failsafeProcedure, failsafeRecoveryDelay, failsafeStickThreshold, failsafeMinDistance, failsafeMinDistanceProc

Only in MAVLink: flags, gimbal_device_id, pitch_rate

## MSP2_SENSOR_OPTIC_FLOW = OPTICAL_FLOW

Then HIL_OPTICAL_FLOW, OPTICAL_FLOW_RAD.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| motionX |  | flow_rate_x | rad/s | 0.54 |
| motionY |  | flow_rate_y | rad/s | 0.51 |
| quality |  | quality |  | 0.46 |

Only in MSP: nothing

Only in MAVLink: time_usec, sensor_id, flow_x, flow_y, flow_comp_m_x, flow_comp_m_y, ground_distance

## MSP_NAV_STATUS = NAV_CONTROLLER_OUTPUT

Then MISSION_ITEM_INT, UALBERTA_SYS_STATUS.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| targetHeading | degrees | nav_bearing | deg | 0.64 |
| activeWpNumber |  | wp_dist | m | 0.48 |
| activeWpAction |  | target_bearing | deg | 0.34 |

Only in MSP: navMode, navState, navError

Only in MAVLink: nav_roll, nav_pitch, alt_error, aspd_error, xtrack_error

## MSP_FAILSAFE_CONFIG = WATER_DEPTH

Then HIGH_LATENCY, ASLCTRL_DATA.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| failsafeFWPitchAngle | deci-degrees | pitch | rad | 0.50 |
| failsafeFWYawRate | deg/s | yaw | rad | 0.48 |
| failsafeFWRollAngle | deci-degrees | roll | rad | 0.46 |

Only in MSP: failsafeDelay, failsafeOffDelay, failsafeThrottle, legacyKillSwitch, failsafeThrottleLowDelay, failsafeProcedure, failsafeRecoveryDelay, failsafeStickThreshold, failsafeMinDistance, failsafeMinDistanceProc

Only in MAVLink: time_boot_ms, id, healthy, lat, lng, alt, distance, temperature

## MSP2_INAV_SERVO_CONFIG = PARAM_MAP_RC

Then SERVO_OUTPUT_RAW, OSD_PARAM_SHOW_CONFIG_REPLY.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| max | PWM | param_value_max |  | 0.51 |
| min | PWM | param_value_min |  | 0.49 |
| rate | % (-125 to 125) | scale |  | 0.38 |

Only in MSP: middle

Only in MAVLink: param_id, param_index, parameter_rc_channel_index, param_value0

## MSP_SET_LED_STRIP_MODECOLOR = LED_STRIP_STATE

Then LED_STRIP_CONFIG, AVAILABLE_MODES_MONITOR.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| directionOrSpecialIndex |  | index |  | 0.48 |
| modeIndex |  | length |  | 0.45 |
| colorIndex |  | colors |  | 0.45 |

Only in MSP: nothing

Only in MAVLink: id, following_flight_mode

## MSP_SET_ADVANCED_CONFIG = SENS_MPPT

Then GIMBAL_CONTROL, SERVO_OUTPUT_RAW.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| motorPwmProtocol | Enum | mppt1_pwm | us | 0.46 |
| motorPwmRate | Hz | mppt2_pwm | us | 0.46 |
| servoPwmRate | Hz | mppt3_pwm | us | 0.41 |

Only in MSP: gyroSyncDenom, pidProcessDenom, useUnsyncedPwm, legacyGyroSync

Only in MAVLink: mppt_timestamp, mppt1_volt, mppt1_amp, mppt1_status, mppt2_volt, mppt2_amp, mppt2_status, mppt3_volt, mppt3_amp, mppt3_status

## MSP2_INAV_FLIGHT_AXIS_RATE_OVERRIDE = PID_TUNING

Then MANUAL_SETPOINT, ADAP_TUNING.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| rateTargetRoll | deg/s | desired |  | 0.58 |
| rateTargetPitch | deg/s | achieved |  | 0.38 |
| rateTargetYaw | deg/s | SRate |  | 0.35 |

Only in MSP: overrideMask

Only in MAVLink: FF, P, I, D, PDmod

## MSP2_INAV_CUSTOM_OSD_ELEMENT = PARAM_EXT_VALUE

Then LED_CONTROL, LOG_REQUEST_DATA.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| elementIndex |  | param_index |  | 0.49 |
| partType |  | param_type |  | 0.44 |
| partValue |  | param_id |  | 0.36 |

Only in MSP: visibilityType, visibilityValue, elementText

Only in MAVLink: param_value, param_count

## MSP2_COMMON_SET_MOTOR_MIXER = MANUAL_SETPOINT

Then GIMBAL_MANAGER_SET_MANUAL_CONTROL, RADIO_CALIBRATION.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| yawWeight | Scaled (0-4000) | yaw | rad/s | 0.51 |
| pitchWeight | Scaled (0-4000) | pitch | rad/s | 0.40 |
| throttleWeight | Scaled (0-4000) | thrust |  | 0.35 |

Only in MSP: motorIndex, rollWeight

Only in MAVLink: time_boot_ms, roll, mode_switch, manual_override_switch

## MSP_RTH_AND_LAND_CONFIG = VFR_HUD

Then DEEPSTALL, HIGH_LATENCY.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| rthAltitude | cm | alt | m | 0.45 |
| landMinAltVspd | cm/s | groundspeed | m/s | 0.41 |
| landMaxAltVspd | cm/s | airspeed | m/s | 0.38 |

Only in MSP: minRthDistance, rthClimbFirst, rthClimbIgnoreEmerg, rthTailFirst, rthAllowLanding, rthAltControlMode, rthAbortThreshold, landSlowdownMinAlt, landSlowdownMaxAlt, emergDescentRate

Only in MAVLink: heading, throttle, climb

## MSP_IDENT = COMPONENT_INFORMATION_BASIC

Then UAVCAN_NODE_INFO, AUTOPILOT_VERSION.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| MultiWii version | n/a | hardware_version |  | 0.42 |
| MSP Version | n/a | software_version |  | 0.41 |
| Platform Capability | Bitmask | capabilities |  | 0.38 |

Only in MSP: Mixer Mode

Only in MAVLink: time_boot_ms, time_manufacture_s, vendor_name, model_name, serial_number

## MSP_SET_OSD_CONFIG = OSD_PARAM_CONFIG

Then OSD_PARAM_SHOW_CONFIG, ALTITUDE.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| itemIndex | Index | osd_index |  | 0.56 |
| timerAlarm | minutes | min_value |  | 0.34 |
| units | Enum | osd_screen |  | 0.31 |

Only in MSP: selector, videoSystem, rssiAlarm, capAlarm, altAlarm, distAlarm, negAltAlarm, itemPosition

Only in MAVLink: request_id, param_id, config_type, max_value, increment

## MSP_SDCARD_SUMMARY = STORAGE_INFORMATION

Then ONBOARD_COMPUTER_STATUS, CAMERA_CAPTURE_STATUS.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| totalSpaceKB |  | total_capacity | MiB | 0.43 |
| freeSpaceKB |  | available_capacity | MiB | 0.37 |
| sdCardState |  | status |  | 0.36 |

Only in MSP: sdCardSupported, fsError

Only in MAVLink: time_boot_ms, storage_id, storage_count, used_capacity, read_speed, write_speed, type, name, storage_usage

## MSP_UID = OPEN_DRONE_ID_BASIC_ID

Then LOG_REQUEST_LIST, DEBUG_FLOAT_ARRAY.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| uid1 |  | uas_id |  | 0.44 |
| uid0 |  | id_type |  | 0.40 |
| uid2 |  | id_or_mac |  | 0.33 |

Only in MSP: nothing

Only in MAVLink: ua_type

## MSP_SET_SENSOR_CONFIG = SENSOR_OFFSETS

Then OPTICAL_FLOW_RAD, HIL_OPTICAL_FLOW.

| MSP | unit | MAVLink | unit | sure |
|---|---|---|---|---|
| accHardware |  | accel_cal_x |  | 0.40 |
| baroHardware |  | raw_press |  | 0.35 |
| magHardware |  | mag_ofs_z |  | 0.31 |

Only in MSP: pitotHardware, rangefinderHardware, opflowHardware

Only in MAVLink: mag_ofs_x, mag_ofs_y, mag_declination, raw_temp, gyro_cal_x, gyro_cal_y, gyro_cal_z, accel_cal_y, accel_cal_z

## Too little to go by

MSP2_ADSB_LIMITS, MSP2_ADSB_VEHICLE_COUNT, MSP2_ADSB_WARNING_VEHICLE_ICAO, MSP2_BLACKBOX_CONFIG, MSP2_COMMON_GET_RADAR_GPS, MSP2_COMMON_MOTOR_MIXER, MSP2_COMMON_PG_LIST, MSP2_COMMON_SERIAL_CONFIG, MSP2_COMMON_SETTING, MSP2_COMMON_SET_SERIAL_CONFIG, MSP2_COMMON_SET_SETTING, MSP2_COMMON_SET_TZ, MSP2_COMMON_TZ, MSP2_INAV_AIR_SPEED, MSP2_INAV_ARM_DISARM, MSP2_INAV_CUSTOM_OSD_ELEMENTS, MSP2_INAV_DEBUG, MSP2_INAV_DRONECAN_ASYNC_REQUEST, MSP2_INAV_DRONECAN_ASYNC_RESULT, MSP2_INAV_ESC_RPM, MSP2_INAV_ESC_SRXL2_CALIBRATE, MSP2_INAV_ESC_SRXL2_STATUS, MSP2_INAV_ESC_TELEM, MSP2_INAV_EZ_TUNE, MSP2_INAV_EZ_TUNE_SET, MSP2_INAV_FWUPDT_EXEC, MSP2_INAV_FWUPDT_PREPARE, MSP2_INAV_FWUPDT_STORE, MSP2_INAV_GEOZONE, MSP2_INAV_GPS_UBLOX_COMMAND, MSP2_INAV_GVAR_STATUS, MSP2_INAV_LED_STRIP_CONFIG_EX, MSP2_INAV_LOGIC_CONDITIONS, MSP2_INAV_LOGIC_CONDITIONS_CONFIGURED, MSP2_INAV_LOGIC_CONDITIONS_SINGLE, MSP2_INAV_LOGIC_CONDITIONS_STATUS, MSP2_INAV_MAG_UNALIGNED, MSP2_INAV_MC_BRAKING, MSP2_INAV_MISC2, MSP2_INAV_MIXER, MSP2_INAV_NAV_TARGET, MSP2_INAV_OSD_LAYOUTS, MSP2_INAV_OSD_PREFERENCES, MSP2_INAV_OSD_SET_LAYOUT_ITEM, MSP2_INAV_OSD_SET_PREFERENCES, MSP2_INAV_OSD_UPDATE_POSITION, MSP2_INAV_OUTPUT_ASSIGNMENT, MSP2_INAV_OUTPUT_MAPPING, MSP2_INAV_OUTPUT_MAPPING_EXT, MSP2_INAV_OUTPUT_MAPPING_EXT2, MSP2_INAV_PROGRAMMING_PID, MSP2_INAV_PROGRAMMING_PID_STATUS, MSP2_INAV_QUERY_OUTPUT_ASSIGNMENT, MSP2_INAV_RATE_DYNAMICS, MSP2_INAV_SAFEHOME, MSP2_INAV_SELECT_BATTERY_PROFILE, MSP2_INAV_SELECT_MIXER_PROFILE, MSP2_INAV_SERVO_MIXER, MSP2_INAV_SET_ALT_TARGET, MSP2_INAV_SET_AUX_RC, MSP2_INAV_SET_CRUISE_HEADING, MSP2_INAV_SET_CUSTOM_OSD_ELEMENTS, MSP2_INAV_SET_GEOZONE, MSP2_INAV_SET_GLOBAL_TARGET, MSP2_INAV_SET_GVAR, MSP2_INAV_SET_LED_STRIP_CONFIG_EX, MSP2_INAV_SET_LOGIC_CONDITIONS, MSP2_INAV_SET_MC_BRAKING, MSP2_INAV_SET_MIXER, MSP2_INAV_SET_PROGRAMMING_PID, MSP2_INAV_SET_RATE_DYNAMICS, MSP2_INAV_SET_SAFEHOME, MSP2_INAV_SET_SERVO_CONFIG, MSP2_INAV_SET_SERVO_MIXER, MSP2_INAV_SET_TEMP_SENSOR_CONFIG, MSP2_INAV_SET_TIMER_OUTPUT_MODE, MSP2_INAV_SET_WP_INDEX, MSP2_INAV_STATUS, MSP2_INAV_TEMPERATURES, MSP2_INAV_TIMER_OUTPUT_MODE, MSP2_INAV_TIMESYNC, MSP2_INAV_WIND, MSP2_PID, MSP2_RX_BIND, MSP2_SENSOR_COMPASS, MSP2_SENSOR_HEADTRACKER, MSP2_SENSOR_RANGEFINDER, MSP2_SET_BLACKBOX_CONFIG, MSP2_SET_PID, MSP_3D, MSP_ACTIVEBOXES, MSP_ADJUSTMENT_RANGES, MSP_ADVANCED_CONFIG, MSP_ALTITUDE, MSP_API_VERSION, MSP_BLACKBOX_CONFIG, MSP_BOXIDS, MSP_BOXNAMES, MSP_BUILD_INFO, MSP_COMP_GPS, MSP_DATAFLASH_READ, MSP_DATAFLASH_SUMMARY, MSP_DEBUG, MSP_DEBUGMSG, MSP_DISPLAYPORT, MSP_FC_VARIANT, MSP_FEATURE, MSP_FILTER_CONFIG, MSP_INAV_PID, MSP_LED_COLORS, MSP_LED_STRIP_CONFIG, MSP_LOOP_TIME, MSP_MISC, MSP_MIXER, MSP_MODE_RANGES, MSP_MOTOR, MSP_NAME, MSP_OSD_CHAR_WRITE, MSP_OSD_CONFIG, MSP_PIDNAMES, MSP_PID_ADVANCED, MSP_RC, MSP_RC_DEADBAND, MSP_RSSI_CONFIG, MSP_RTC, MSP_RX_CONFIG, MSP_RX_MAP, MSP_SELECT_SETTING, MSP_SENSOR_ALIGNMENT, MSP_SENSOR_CONFIG, MSP_SERVO, MSP_SERVO_CONFIGURATIONS, MSP_SERVO_MIX_RULES, MSP_SET_3D, MSP_SET_ADJUSTMENT_RANGE, MSP_SET_BOARD_ALIGNMENT, MSP_SET_CURRENT_METER_CONFIG, MSP_SET_FEATURE, MSP_SET_FILTER_CONFIG, MSP_SET_FW_CONFIG, MSP_SET_HEAD, MSP_SET_INAV_PID, MSP_SET_LED_COLORS, MSP_SET_LED_STRIP_CONFIG, MSP_SET_LOOP_TIME, MSP_SET_MIXER, MSP_SET_MODE_RANGE, MSP_SET_MOTOR, MSP_SET_NAME, MSP_SET_NAV_POSHOLD, MSP_SET_PASSTHROUGH, MSP_SET_PID_ADVANCED, MSP_SET_RAW_GPS, MSP_SET_RAW_RC, MSP_SET_RC_DEADBAND, MSP_SET_RSSI_CONFIG, MSP_SET_RTC, MSP_SET_RTH_AND_LAND_CONFIG, MSP_SET_RX_CONFIG, MSP_SET_RX_MAP, MSP_SET_SENSOR_ALIGNMENT, MSP_SET_SERVO_CONFIGURATION, MSP_SET_SERVO_MIX_RULE, MSP_SET_TX_INFO, MSP_SET_VTX_CONFIG, MSP_SONAR_ALTITUDE, MSP_STATUS, MSP_STATUS_EX, MSP_TX_INFO, MSP_VOLTAGE_METER_CONFIG, MSP_VTXTABLE_POWERLEVEL, MSP_VTX_CONFIG, MSP_WP, MSP_WP_GETINFO, MSP_WP_MISSION_LOAD, MSP_WP_MISSION_SAVE
