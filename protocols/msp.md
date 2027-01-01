# msp: what does it mean in cot and mavlink?

Made by a machine that never saw the names. **Nobody has checked it.**

*Sure* is how many of 100 wrong ones are further away. From 95 it says yes, and below 50 nothing like it.

| msp | cot | sure | mavlink | sure |
|---|---|---|---|---|
| MSP2_INAV_FULL_LOCAL_POSE.yaw deci-degrees | attitude.yaw | 80 | WATER_DEPTH.yaw rad | 98 |
| MSP2_INAV_SAFEHOME.longitude  | vertex.lon | 78 | HOME_POSITION.longitude degE7 | 100 |
| MSP2_INAV_SET_SAFEHOME.longitude  | vertex.lon | 78 | HOME_POSITION.longitude degE7 | 100 |
| MSP2_INAV_SAFEHOME.latitude  | vertex.lat | 74 | GPS_GLOBAL_ORIGIN.latitude degE7 | 100 |
| MSP2_INAV_SET_SAFEHOME.latitude  | vertex.lat | 74 | GPS_GLOBAL_ORIGIN.latitude degE7 | 100 |
| MSP_WP.latitude deg * 1e7 | vertex.lat | 71 | GPS_GLOBAL_ORIGIN.latitude degE7 | 100 |
| MSP_SET_WP.latitude deg * 1e7 | vertex.lat | 71 | GPS_GLOBAL_ORIGIN.latitude degE7 | 100 |
| MSP2_INAV_SET_GLOBAL_TARGET.latitude deg * 1e7 | vertex.lat | 71 | GPS_GLOBAL_ORIGIN.latitude degE7 | 100 |
| MSP_WP.longitude deg * 1e7 | vertex.lon | 68 | HOME_POSITION.longitude degE7 | 100 |
| MSP_SET_WP.longitude deg * 1e7 | vertex.lon | 68 | HOME_POSITION.longitude degE7 | 100 |
| MSP2_INAV_SET_GLOBAL_TARGET.longitude deg * 1e7 | vertex.lon | 68 | HOME_POSITION.longitude degE7 | 100 |
| MSP_ATTITUDE.roll deci-degrees | sensor.roll | 65 | WATER_DEPTH.roll rad | 100 |
| MSP2_INAV_FULL_LOCAL_POSE.roll deci-degrees | sensor.roll | 65 | WATER_DEPTH.roll rad | 100 |
| MSP_ATTITUDE.yaw degrees | attitude.yaw | 75 | SIM_STATE.yaw rad | 89 |
| MSP_RAW_GPS.longitude deg * 1e7 | vertex.lon | 61 | GPS_GLOBAL_ORIGIN.longitude degE7 | 100 |
| MSP_SET_RAW_GPS.longitude deg * 1e7 | vertex.lon | 61 | GLOBAL_POSITION_INT_COV.lon degE7 | 100 |
| MSP2_SENSOR_GPS.longitude deg * 1e7 | vertex.lon | 61 | GLOBAL_POSITION_INT_COV.lon degE7 | 100 |
| MSP2_COMMON_SET_RADAR_POS.longitude deg * 1e7 | vertex.lon | 60 | RALLY_POINT.lng degE7 | 100 |
| MSP_RAW_GPS.latitude deg * 1e7 | vertex.lat | 61 | GPS_GLOBAL_ORIGIN.latitude degE7 | 96 |
| MSP_RC_TUNING.yawRate  | attitude.yaw | 64 | MANUAL_SETPOINT.yaw rad/s | 92 |
| MSP2_INAV_NAV_TARGET.lonTarget 1e-7 deg | vertex.lon | 61 | GLOBAL_POSITION_INT.lon degE7 | 91 |
| MSP2_INAV_NAV_TARGET.latTarget 1e-7 deg | point.lat | 60 | AVSS_DRONE_POSITION.lat degE7 | 91 |
| MSP2_SENSOR_GPS.trueYaw deg * 100 | attitude.yaw | 61 | GLOBAL_POSITION_INT.hdg cdeg | 89 |
| MSP_ATTITUDE.pitch deci-degrees | nothing, not even attitude.pitch | 49 | WATER_DEPTH.pitch rad | 100 |
| MSP2_INAV_FULL_LOCAL_POSE.pitch deci-degrees | nothing, not even attitude.pitch | 49 | WATER_DEPTH.pitch rad | 100 |
| MSP2_INAV_WIND.windAngle degrees | track.course | 55 | WIND.direction deg | 95 |
| MSP_BOARD_ALIGNMENT.yawAlign deci-degrees | attitude.yaw | 61 | GIMBAL_MANAGER_SET_PITCHYAW.yaw rad | 85 |
| MSP_SIMULATOR.stabilizedYaw  | attitude.yaw | 74 | MANUAL_SETPOINT.yaw rad/s | 69 |
| MSP2_INAV_FLIGHT_AXIS_ANGLE_OVERRIDE.angleTargetYaw deci-degrees | attitude.yaw | 56 | WATER_DEPTH.yaw rad | 86 |
| MSP_BOARD_ALIGNMENT.rollAlign deci-degrees | sensor.roll | 60 | STORM32_GIMBAL_MANAGER_CORRECT_ROLL.roll rad | 80 |
| MSP2_INAV_RATE_PROFILE.manualYawRate  | attitude.yaw | 54 | MANUAL_SETPOINT.yaw rad/s | 85 |
| MSP2_COMMON_SET_RADAR_POS.latitude deg * 1e7 | nothing, not even vertex.lat | 41 | FENCE_POINT.lat deg | 96 |
| MSP2_INAV_FWUPDT_PREPARE.firmwareSize  | image.size | 56 | LOG_REQUEST_DATA.count bytes | 78 |
| MSP2_INAV_RATE_PROFILE.stabYawRate  | nothing, not even attitude.yaw | 46 | MANUAL_SETPOINT.yaw rad/s | 87 |
| MSP2_SENSOR_GPS.nedVelNorth cm/s | nothing, not even track.course | 31 | SIM_STATE.vn m/s | 100 |
| MSP2_INAV_LOCAL_TARGET.yaw centi-degrees | nothing, not even attitude.yaw | 46 | NAV_CONTROLLER_OUTPUT.nav_bearing deg | 84 |
| MSP_SIMULATOR.attitudeYaw  | attitude.yaw | 61 | VISION_POSITION_ESTIMATE.yaw rad | 68 |
| MSP2_SENSOR_GPS.nedVelDown cm/s | nothing, not even track.slope | 27 | TARGET_COORD.vz m/s | 100 |
| MSP_SET_WP.altitude cm | nothing, not even vertex.lat | 26 | UTM_GLOBAL_POSITION.alt mm | 100 |
| MSP2_INAV_GEOZONE_VERTEX.longitude deg * 1e7 | nothing, not even vertex.lon | 37 | RALLY_POINT.lng degE7 | 86 |
| MSP2_INAV_SET_GEOZONE_VERTEX.longitude deg * 1e7 | nothing, not even vertex.lon | 37 | RALLY_POINT.lng degE7 | 86 |
| MSP2_COMMON_GET_RADAR_GPS.poiLatitude deg * 1e7 | nothing, not even vertex.lat | 40 | RALLY_POINT.lat degE7 | 80 |
| MSP_CALIBRATION_DATA.magZeroZ Raw ADC | nothing, not even sensor.azimuth | 18 | SENSOR_OFFSETS.mag_ofs_z | 100 |
| MSP2_COMMON_SET_MOTOR_MIXER.yawWeight Scaled (0-4000) | nothing, not even attitude.yaw | 46 | MANUAL_SETPOINT.yaw rad/s | 71 |
| MSP_RAW_GPS.altitude cm | nothing, not even vertex.hae | 16 | GLOBAL_POSITION_INT_COV.alt mm | 100 |
| MSP2_COMMON_GET_RADAR_GPS.poiLongitude deg * 1e7 | nothing, not even vertex.lon | 36 | RALLY_POINT.lng degE7 | 80 |
| MSP2_SENSOR_GPS.nedVelEast cm/s | nothing, not even track.course | 15 | TARGET_COORD.vy m/s | 100 |
| MSP_CALIBRATION_DATA.magZeroY Raw ADC | nothing, not even sensor.azimuth | 14 | SENSOR_OFFSETS.mag_ofs_y | 100 |
| MSP_SIMULATOR.imuYaw  | attitude.yaw | 52 | SIM_STATE.yaw rad | 61 |
| MSP_SIMULATOR.attitudePitch  | nothing, not even attitude.pitch | 31 | NAV_CONTROLLER_OUTPUT.nav_pitch deg | 81 |
| MSP_CALIBRATION_DATA.magZeroX Raw ADC | nothing, not even sensor.azimuth | 14 | SET_MAG_OFFSETS.mag_ofs_x | 96 |
| MSP2_ADSB_VEHICLE.alt cm | nothing, not even vertex.hae | 14 | WATER_DEPTH.alt m | 95 |
| MSP_MISC.magDeclination 0.1 degrees | nothing, not even track.course | 12 | SENSOR_OFFSETS.mag_declination rad | 96 |
| MSP2_INAV_MISC.magDeclination 0.1 degrees | nothing, not even track.course | 12 | SENSOR_OFFSETS.mag_declination rad | 96 |
| MSP_SET_RAW_GPS.altitude m | nothing, not even vertex.hae | 16 | UTM_GLOBAL_POSITION.alt mm | 91 |
| MSP2_INAV_SET_GEOZONE_VERTEX.longitude deg * 1e7 | nothing, not even vertex.lon | 23 | FENCE_POINT.lng deg | 84 |
| MSP_RAW_GPS.speed cm/s | nothing, not even spin.roll | 6 | VFR_HUD.groundspeed m/s | 100 |
| MSP_SET_RAW_GPS.speed cm/s | nothing, not even spin.roll | 6 | VFR_HUD.groundspeed m/s | 100 |
| MSP2_SENSOR_GPS.mslAltitude cm | nothing, not even point.hae | 6 | HIGH_LATENCY2.altitude m | 100 |
| MSP2_INAV_ANALOG.percentageRemaining % | nothing, not even image.size | 6 | HIGH_LATENCY.battery_remaining % | 100 |
| MSP2_INAV_MISC2.uptimeSeconds Seconds | nothing, not even event.time | 6 | ONBOARD_COMPUTER_STATUS.uptime ms | 100 |
| MSP2_INAV_DRONECAN_NODES.vendor_status_code  | nothing, not even request.notify | 6 | UAVCAN_NODE_STATUS.vendor_specific_status_code | 100 |
| MSP2_INAV_DRONECAN_ASYNC_RESULT.node_id  | nothing, not even link.uid | 14 | LANDING_TARGET.target_num | 92 |
| MSP_COMP_GPS.directionToHome degrees | nothing, not even track.course | 45 | VFR_HUD.heading deg | 60 |
| MSP2_SENSOR_GPS.hVelAccuracy cm/s | nothing, not even track.eSpeed | 13 | WIND_COV.horiz_accuracy m/s | 92 |
| MSP_SIMULATOR.gpsVelN  | nothing, not even track.course | 18 | AIRSPEED_AUTOCAL.vx m/s | 87 |
| MSP2_COMMON_SET_RADAR_POS.altitude cm | nothing, not even vertex.hae | 19 | UTM_GLOBAL_POSITION.alt mm | 86 |
| MSP_BOARD_ALIGNMENT.pitchAlign deci-degrees | nothing, not even attitude.pitch | 38 | GIMBAL_MANAGER_SET_PITCHYAW.pitch rad | 67 |
| MSP_SET_RAW_GPS.numSat Count | nothing, not even image.bands | 4 | GPS_STATUS.satellites_visible | 100 |
| MSP2_SENSOR_GPS.gpsWeek  | nothing, not even point.lon | 4 | GPS_INPUT.time_week | 100 |
| MSP_WP.altitude cm | nothing, not even vertex.lat | 23 | UTM_GLOBAL_POSITION.alt mm | 80 |
| MSP_BATTERY_STATE.cellCount Count | nothing, not even image.bands | 8 | SMART_BATTERY_INFO.cells_in_series | 95 |
| MSP_SIMULATOR.attitudeRoll  | nothing, not even sensor.roll | 19 | NAV_CONTROLLER_OUTPUT.nav_roll deg | 84 |
| MSP_FW_CONFIG.loiterRadius cm | nothing, not even point.ce | 2 | FW_SOARING_DATA.LoiterRadius m | 100 |
| MSP2_SENSOR_AIRSPEED.diffPressurePa Pa | nothing, not even spin.pitch | 2 | SCALED_PRESSURE3.press_diff hPa | 100 |
| MSP2_ADSB_VEHICLE_LIST.emitterType  | nothing, not even event.type | 2 | UAVIONIX_ADSB_OUT_CFG.emitterType | 100 |
| MSP_RTC.seconds Seconds | nothing, not even event.time | 7 | CAMERA_IMAGE_CAPTURED.time_utc us | 95 |
| MSP_RC_DEADBAND.yawDeadband PWM | nothing, not even attitude.yaw | 40 | TRAJECTORY_REPRESENTATION_WAYPOINTS.pos_yaw rad | 61 |
| MSP_GPSSTATISTICS.errors Count | nothing, not even point.ce | 6 | GNSS_INTEGRITY.system_errors | 95 |
| MSP2_INAV_DRONECAN_NODES.health  | nothing, not even request.notify | 6 | UAVCAN_NODE_STATUS.health | 95 |
| MSP2_SENSOR_GPS.vPosAccuracy mm | nothing, not even track.eSlope | 2 | OPEN_DRONE_ID_LOCATION.vertical_accuracy | 98 |
| MSP_STATUS.i2cErrors Count | nothing, not even image.bands | 0 | HWSTATUS.I2Cerr | 100 |
| MSP_STATUS_EX.i2cErrors Count | nothing, not even point.ce | 0 | HWSTATUS.I2Cerr | 100 |
| MSP2_SENSOR_BAROMETER.pressurePa Pa | nothing, not even spin.pitch | 0 | HIGHRES_IMU.abs_pressure hPa | 100 |
| MSP2_SENSOR_BAROMETER.temp 0.01 deg C | nothing, not even spin.pitch | 0 | OPTICAL_FLOW_RAD.temperature cdegC | 100 |
| MSP2_SENSOR_AIRSPEED.temp 0.01 deg C | nothing, not even spin.pitch | 0 | OPTICAL_FLOW_RAD.temperature cdegC | 100 |
| MSP2_INAV_STATUS.i2cErrors Count | nothing, not even point.ce | 0 | HWSTATUS.I2Cerr | 100 |
| MSP_GPSSTATISTICS.epv cm | nothing, not even vertex.lat | 6 | GPS_INPUT.vert_accuracy m | 94 |
| MSP_GPSSTATISTICS.eph cm | nothing, not even vertex.lat | 11 | GPS_INPUT.horiz_accuracy m | 89 |
| MSP2_SENSOR_RANGEFINDER.distanceMm mm | nothing, not even sensor.range | 11 | OPTICAL_FLOW.ground_distance m | 88 |
| MSP_RAW_GPS.hdop HDOP * 100 | nothing, not even point.lat | 2 | GPS2_RAW.eph | 97 |
| MSP_GPSSTATISTICS.hdop HDOP * 100 | nothing, not even point.lat | 2 | GPS2_RAW.eph | 97 |
| MSP2_INAV_DRONECAN_NODES.uptime_sec s | nothing, not even event.time | 4 | UAVCAN_NODE_STATUS.uptime_sec s | 95 |
| MSP2_INAV_TEMP_SENSOR_CONFIG.address  | nothing, not even sensor.model | 9 | HIL_SENSOR.id | 89 |
| MSP_SET_RAW_GPS.fixType Enum | nothing, not even sensor.type | 0 | HIGH_LATENCY.gps_fix_type | 98 |
| MSP_FAILSAFE_CONFIG.failsafeFWYawRate deg/s | nothing, not even attitude.yaw | 40 | GIMBAL_MANAGER_SET_PITCHYAW.yaw_rate rad/s | 58 |
| MSP2_INAV_GEOZONE_VERTEX.latitude deg * 1e7 | nothing, not even vertex.lat | 27 | FENCE_POINT.lat deg | 70 |
| MSP2_INAV_SET_GEOZONE_VERTEX.latitude deg * 1e7 | nothing, not even vertex.lat | 27 | FENCE_POINT.lat deg | 70 |
| MSP_SET_RAW_RC.rcChannels PWM | nothing, not even image.bands | 14 | RADIO_RC_CHANNELS.count | 84 |
| MSP2_SENSOR_GPS.hPosAccuracy mm | nothing, not even point.le | 2 | OPEN_DRONE_ID_LOCATION.horizontal_accuracy | 96 |
| MSP2_ADSB_VEHICLE_LIST.lat 1e-7 deg | nothing, not even vertex.lat | 41 | GPS_GLOBAL_ORIGIN.latitude degE7 | 56 |
| MSP_SET_WP.param1 Varies | nothing, not even remarks.to | 2 | PARAM_EXT_VALUE.param_value | 96 |
| MSP2_ADSB_VEHICLE.lon 1e-7 deg | nothing, not even vertex.lon | 23 | GPS_GLOBAL_ORIGIN.longitude degE7 | 74 |
| MSP2_INAV_ANALOG.rssi Raw (0-1023) | nothing, not even contact.modulation | 2 | GSM_LINK_STATUS.rssi | 95 |
| MSP2_INAV_SET_GEOZONE_VERTEX.latitude deg * 1e7 | nothing, not even vertex.lat | 20 | TARGET_SET_COORD.lat degE7 | 77 |
| MSP_SET_WP.param2 Varies | nothing, not even remarks.to | 2 | PARAM_EXT_VALUE.param_value | 95 |
| MSP2_SENSOR_GPS.fixType Enum | nothing, not even vertex.lat | 2 | HIGH_LATENCY.gps_fix_type | 95 |
| MSP2_INAV_SET_RATE_PROFILE.manualYawRate  | nothing, not even attitude.yaw | 15 | MANUAL_SETPOINT.yaw rad/s | 80 |
| MSP2_INAV_ANALOG.remainingCapacity Capacity unit (`batteryMetersConfig()->capacity_unit`) | nothing, not even image.size | 6 | HIGH_LATENCY.battery_remaining % | 90 |
| MSP_SET_MODE_RANGE.rangeIndex Index | nothing, not even image.bands | 0 | AVAILABLE_MODES.mode_index | 96 |
| MSP_RAW_GPS.fixType Enum | nothing, not even point.lat | 0 | HIGH_LATENCY.gps_fix_type | 96 |
| MSP2_INAV_MISC2.throttlePercent % | nothing, not even spin.roll | 0 | HIGH_LATENCY.throttle % | 96 |
| MSP_SET_RC_TUNING.yawRate  | nothing, not even attitude.yaw | 15 | POSITION_TARGET_LOCAL_NED.yaw_rate rad/s | 80 |
| MSP2_INAV_SET_RATE_PROFILE.stabYawRate  | nothing, not even attitude.yaw | 15 | POSITION_TARGET_LOCAL_NED.yaw_rate rad/s | 80 |
| MSP2_ADSB_VEHICLE_LIST.lon 1e-7 deg | nothing, not even vertex.lon | 35 | GPS_GLOBAL_ORIGIN.longitude degE7 | 60 |
| MSP2_INAV_FW_APPROACH.isSeaLevelRef Boolean | nothing, not even vertex.hae | 7 | CAMERA_FEEDBACK.alt_rel m | 89 |
| MSP_FC_VERSION.fcVersionMajor  | nothing, not even contact.freq | 0 | AUTOPILOT_VERSION.flight_sw_version | 95 |
| MSP_SET_LED_STRIP_CONFIG.legacyLedConfig  | nothing, not even image.reason | 0 | LED_STRIP_CONFIG.mode | 95 |
| MSP2_INAV_BATTERY_CONFIG.vbatMaxCell 0.01V | nothing, not even ellipse.extrude | 0 | SMART_BATTERY_INFO.charging_maximum_voltage mV | 95 |
| MSP_SIMULATOR.airspeed  | nothing, not even spin.roll | 14 | ASLCTRL_DATA.AirspeedRef m/s | 80 |
| MSP2_INAV_SET_GEOZONE_VERTEX.radius cm | nothing, not even point.ce | 14 | TARGET_SET_COORD.radius m | 80 |
| MSP2_INAV_FULL_LOCAL_POSE.localPositionNorth cm | nothing, not even ellipse.angle | 7 | HOME_POSITION.x m | 87 |
| MSP2_INAV_SET_ALT_TARGET.altitudeDatum  | nothing, not even vertex.lat | 20 | UTM_GLOBAL_POSITION.alt mm | 74 |
| MSP_SIMULATOR.stabilizedRoll  | nothing, not even sensor.roll | 32 | WATER_DEPTH.roll rad | 61 |
| MSP_BUILD_INFO.gitRevision  | nothing, not even image.size | 2 | UAVCAN_NODE_INFO.sw_vcs_commit | 91 |
| MSP_DATAFLASH_READ.size  | nothing, not even image.size | 7 | DEVICE_OP_READ_REPLY.count | 86 |
| MSP_RAW_IMU.magZ Raw units | nothing, not even sensor.azimuth | 4 | SENSOR_OFFSETS.mag_ofs_z | 89 |
| MSP_SET_LED_STRIP_MODECOLOR.modeIndex  | nothing, not even image.bands | 4 | AVAILABLE_MODES.mode_index | 89 |
| MSP2_ADSB_VEHICLE_LIST.alt cm | nothing, not even vertex.hae | 12 | WATER_DEPTH.alt m | 80 |
| MSP2_INAV_OPTICAL_FLOW.bodyRateX degrees/s | nothing, not even sensor.roll | 18 | HIL_STATE.rollspeed rad/s | 74 |
| MSP2_INAV_FULL_LOCAL_POSE.localVelocityEast cm/s | nothing, not even track.slope | 11 | SIM_STATE.ve m/s | 80 |
| MSP2_INAV_BATTERY_CONFIG.vbatMinCell 0.01V | nothing, not even ellipse.minor | 0 | BATTERY_INFO.charging_minimum_voltage V | 92 |
| MSP_CALIBRATION_DATA.opflowScale Scale * 256 | nothing, not even image.resolution | 6 | OPTICAL_FLOW_RAD.quality | 86 |
| MSP_RC_TUNING.pitchRate  | nothing, not even attitude.ePitch | 6 | MANUAL_SETPOINT.pitch rad/s | 86 |
| MSP2_INAV_RATE_PROFILE.manualPitchRate  | nothing, not even attitude.pitch | 6 | MANUAL_SETPOINT.pitch rad/s | 86 |
| MSP2_INAV_SET_FW_APPROACH.isSeaLevelRef Boolean | nothing, not even vertex.lat | 6 | HIGH_LATENCY2.target_altitude m | 86 |
| MSP_VTX_CONFIG.bandCount  | nothing, not even image.bands | 39 | ICAROUS_KINEMATIC_BANDS.numBands | 52 |
| MSP2_INAV_AIR_SPEED.airspeed cm/s | nothing, not even spin.roll | 7 | CONTROL_SYSTEM_STATE.airspeed m/s | 84 |
| MSP2_INAV_ARM_DISARM.arm Boolean | nothing, not even event.access | 0 | ESAD_ARMING.arming_request | 91 |
| MSP2_INAV_FULL_LOCAL_POSE.localVelocityNorth cm/s | nothing, not even track.course | 10 | SIM_STATE.vn m/s | 80 |
| MSP_SIMULATOR.gpsVelE  | nothing, not even track.course | 7 | AIRSPEED_AUTOCAL.vy m/s | 84 |
| MSP2_INAV_RATE_PROFILE.manualRcYawExpo  | nothing, not even attitude.yaw | 43 | nothing, not even MANUAL_SETPOINT.yaw rad/s | 48 |
| MSP2_INAV_LOCAL_TARGET.climbRate cm/s | nothing, not even spin.roll | 0 | VFR_HUD.climb m/s | 90 |
| MSP2_INAV_NAV_TARGET.climbRate cm/s | nothing, not even spin.roll | 0 | VFR_HUD.climb m/s | 90 |
| MSP2_COMMON_SET_MSP_RC_INFO.uplinkTxPower mW | nothing, not even contact.modulation | 3 | CELLULAR_STATUS.tx_level dBm | 87 |
| MSP2_INAV_RATE_PROFILE.stabRcYawExpo  | nothing, not even attitude.yaw | 35 | MANUAL_SETPOINT.yaw rad/s | 55 |
| MSP2_INAV_SERVO_MIXER.speed  | nothing, not even spin.roll | 6 | PID_TUNING.SRate | 84 |
| MSP2_INAV_SET_SERVO_MIXER.speed  | nothing, not even spin.roll | 6 | PID_TUNING.SRate | 84 |
| MSP2_INAV_WIND.windSpeed cm/s | nothing, not even track.course | 6 | HIGH_LATENCY2.windspeed m/s*5 | 84 |
| MSP_RAW_IMU.magY Raw units | nothing, not even sensor.azimuth | 2 | SET_MAG_OFFSETS.mag_ofs_y | 89 |
| MSP2_COMMON_SET_MSP_RC_LINK_STATS.uplinkSNR dB | nothing, not even image.resolution | 2 | GPS_STATUS.satellite_snr dB | 89 |
| MSP2_SENSOR_GPS.satellitesInView Count | nothing, not even image.bands | 2 | GPS_STATUS.satellites_visible | 89 |
| MSP_SIMULATOR.gpsFixType Enum | nothing, not even image.georegistered | 2 | HIGH_LATENCY.gps_fix_type | 88 |
| MSP_SIMULATOR.debugValue  | nothing, not even contact.dsn | 0 | NAMED_VALUE_STRING.value | 90 |
| MSP2_INAV_SET_LOCAL_TARGET.posX cm | nothing, not even ellipse.angle | 0 | CONTROL_SYSTEM_STATE.x_pos m | 90 |
| MSP_NAV_STATUS.targetHeading degrees | nothing, not even sensor.azimuth | 1 | NAV_CONTROLLER_OUTPUT.nav_bearing deg | 88 |
| MSP2_ADSB_VEHICLE_LIST.tslc s | nothing, not even event.time | 9 | ADSB_VEHICLE.tslc s | 80 |
| MSP2_SENSOR_COMPASS.timeMs ms | nothing, not even event.time | 8 | NAV_FILTER_BIAS.usec | 80 |
| MSP2_SENSOR_BAROMETER.timeMs ms | nothing, not even event.time | 8 | NAV_FILTER_BIAS.usec | 80 |
| MSP2_SENSOR_AIRSPEED.timeMs ms | nothing, not even event.time | 8 | NAV_FILTER_BIAS.usec | 80 |
| MSP2_COMMON_SET_MSP_RC_INFO.downlinkTxPower mW | nothing, not even contact.modulation | 2 | CELLULAR_STATUS.tx_level dBm | 86 |
| MSP_FC_VERSION.fcVersionMinor  | nothing, not even contact.freq | 0 | AUTOPILOT_VERSION.flight_sw_version | 89 |
| MSP_VOLTAGE_METER_CONFIG.vbatMinCell 0.1V | nothing, not even contact.freq | 0 | SMART_BATTERY_INFO.resting_minimum_voltage mV | 89 |
| MSP_ANALOG.rssi 0-1023 or % | nothing, not even contact.freq | 0 | RC_CHANNELS_RAW.rssi | 89 |
| MSP_NAV_STATUS.activeWpNumber  | nothing, not even link.uid | 0 | HIGH_LATENCY2.wp_num | 89 |
| MSP_SET_WP.waypointIndex Index | nothing, not even track.course | 0 | HIGH_LATENCY2.wp_num | 89 |
| MSP2_INAV_MISC.vbatMinCell 0.01V | nothing, not even image.analysis | 0 | SMART_BATTERY_INFO.resting_minimum_voltage mV | 89 |
| MSP_SET_TX_INFO.rssi Raw | nothing, not even contact.freq | 3 | GSM_LINK_STATUS.rssi | 86 |
| MSP_FC_VERSION.fcVersionPatch  | nothing, not even dxf.level | 1 | AUTOPILOT_VERSION.flight_sw_version | 87 |
| MSP_SERVO_MIX_RULES.speed 0-255 | nothing, not even spin.roll | 6 | PID_TUNING.SRate | 82 |
| MSP_SET_SERVO_MIX_RULE.speed 0-255 | nothing, not even spin.roll | 6 | PID_TUNING.SRate | 82 |
| MSP_SET_WP.param3 Varies | nothing, not even remarks.to | 2 | PARAM_EXT_VALUE.param_value | 86 |
| MSP2_INAV_SET_LOCAL_TARGET.posY cm | nothing, not even attitude.yaw | 2 | CONTROL_SYSTEM_STATE.y_pos m | 85 |
| MSP2_ADSB_VEHICLE.lat 1e-7 deg | nothing, not even vertex.lat | 26 | GPS_GLOBAL_ORIGIN.latitude degE7 | 61 |
| MSP_RAW_GPS.numSat Count | nothing, not even image.bands | 2 | GPS2_RAW.dgps_numch | 86 |
| MSP_NAV_STATUS.navState  | nothing, not even request.notify | 2 | AIS_VESSEL.navigational_status | 86 |
| MSP2_INAV_LOCAL_TARGET.posZ cm | nothing, not even sensor.azimuth | 2 | CONTROL_SYSTEM_STATE.z_pos m | 86 |
| MSP2_ADSB_VEHICLE.callsign  | nothing, not even contact.callsign | 19 | AIS_VESSEL.callsign | 69 |
| MSP_WP.waypointIndex  | nothing, not even track.course | 0 | HIGH_LATENCY2.wp_num | 87 |
| MSP2_INAV_DRONECAN_ASYNC_RESULT.service_id  | nothing, not even request.authority | 8 | SECURE_COMMAND_REPLY.sequence | 78 |
| MSP_RTC.millis Milliseconds | nothing, not even event.time | 6 | CAMERA_IMAGE_CAPTURED.time_utc us | 80 |
| MSP_GPSSVINFO.hdopTensDigit  | nothing, not even point.lat | 2 | GPS2_RAW.eph | 84 |
| MSP_MISC.maxThrottle PWM | nothing, not even track.speed | 0 | COMPASSMOT_STATUS.throttle d% | 86 |
| MSP2_INAV_MISC.maxThrottle PWM | nothing, not even track.speed | 0 | COMPASSMOT_STATUS.throttle d% | 86 |
| MSP2_INAV_FULL_LOCAL_POSE.localPositionEast cm | nothing, not even vertex.lon | 12 | HOME_POSITION.y m | 74 |
| MSP2_INAV_NAV_TARGET.headingTarget degrees | nothing, not even attitude.pitch | 1 | NAV_CONTROLLER_OUTPUT.nav_bearing deg | 86 |
| MSP2_INAV_RATE_PROFILE.stabPitchRate  | nothing, not even attitude.ePitch | 6 | MANUAL_SETPOINT.pitch rad/s | 80 |
| MSP2_ADSB_VEHICLE.emitterType  | nothing, not even event.type | 6 | UAVIONIX_ADSB_OUT_CFG.emitterType | 80 |
| MSP2_INAV_SET_GLOBAL_TARGET.altitudeDatum  | nothing, not even vertex.lat | 16 | UTM_GLOBAL_POSITION.alt mm | 69 |
| MSP2_INAV_NAV_TARGET.altitudeTarget cm | nothing, not even vertex.hae | 11 | BATTLE_DAMAGE_ASSESSMENT.alt m | 74 |
| MSP_WP_GETINFO.maxWaypoints  | nothing, not even polyline.closed | 0 | TRAJECTORY_REPRESENTATION_WAYPOINTS.valid_points | 86 |
| MSP_SERVO.servoOutputs PWM | nothing, not even image.fov | 0 | SERVO_OUTPUT_RAW.servo10_raw us | 86 |
| MSP_ANALOG.vbat 0.1V | nothing, not even image.size | 0 | BATTERY_STATUS.voltages mV | 86 |
| MSP_MISC.vbatMinCell 0.1V | nothing, not even contact.freq | 0 | SMART_BATTERY_INFO.resting_minimum_voltage mV | 86 |
| MSP_WP.waypointIndex Index | nothing, not even attitude.roll | 0 | HIGH_LATENCY2.wp_num | 86 |
| MSP_BATTERY_STATE.capacity mAh | nothing, not even image.size | 0 | SENS_BATMON.current mA | 86 |
| MSP2_COMMON_SETTING_INFO.mode  | nothing, not even contact.modulation | 0 | SET_MODE.target_system | 86 |
| MSP2_INAV_MISC.capacityValue mAh/mWh | nothing, not even image.size | 0 | SENS_BATMON.current mA | 86 |
| MSP2_INAV_BATTERY_CONFIG.capacityValue mAh/mWh | nothing, not even image.size | 0 | SENS_BATMON.current mA | 86 |
| MSP2_ADSB_VEHICLE_LIST.callsign  | nothing, not even contact.callsign | 17 | AIS_VESSEL.callsign | 68 |
| MSP2_INAV_LOCAL_TARGET.velZ cm/s | nothing, not even track.speed | 6 | CONTROL_SYSTEM_STATE.z_vel m/s | 79 |
| MSP2_INAV_MISC.rssiChannel Index | nothing, not even contact.modulation | 6 | MLRS_RADIO_LINK_STATS.rx_rssi2 | 78 |
| MSP_RC.rcChannels PWM | nothing, not even image.bands | 7 | RADIO_RC_CHANNELS.count | 78 |
| MSP2_INAV_SET_ALT_TARGET.altitudeTarget cm | nothing, not even vertex.lat | 7 | BATTLE_DAMAGE_ASSESSMENT.alt m | 78 |
| MSP2_INAV_DRONECAN_NODES.last_seen_ms ms | nothing, not even event.time | 4 | UAVCAN_NODE_INFO.uptime_sec s | 80 |
| MSP_CURRENT_METER_CONFIG.capacity mAh (legacy) | nothing, not even contact.freq | 0 | BATTERY_STATUS_V2.state_of_charge % | 84 |
| MSP_NAV_STATUS.navMode  | nothing, not even request.notify | 0 | UALBERTA_SYS_STATUS.nav_mode | 84 |
| MSP_RC_TUNING.rollRate  | nothing, not even sensor.roll | 17 | MANUAL_SETPOINT.roll rad/s | 67 |
| MSP_SET_RTC.millis Milliseconds | nothing, not even event.time | 6 | NAV_FILTER_BIAS.usec | 78 |
| MSP_RAW_IMU.gyroZ deg/s | nothing, not even spin.yaw | 4 | SENSOR_OFFSETS.gyro_cal_z | 79 |
| MSP_VTX_CONFIG.channelCount  | image.bands | 52 | nothing, not even ICAROUS_KINEMATIC_BANDS.numBands | 31 |
| MSP2_INAV_MISC.vbatMaxCell 0.01V | nothing, not even image.analysis | 0 | SMART_BATTERY_INFO.charging_maximum_voltage mV | 84 |
| MSP_NAV_POSHOLD.userControlMode  | nothing, not even track.course | 3 | HIL_CONTROLS.nav_mode | 81 |
| MSP_UID.uid0  | nothing, not even event.uid | 22 | UAVCAN_NODE_INFO.hw_unique_id | 61 |
| MSP_SET_FEATURE.featureMask Bitmask | nothing, not even image.analysis | 6 | HIL_ACTUATOR_CONTROLS.flags | 77 |
| MSP2_INAV_RATE_PROFILE.manualRollRate  | nothing, not even sensor.roll | 11 | MANUAL_SETPOINT.roll rad/s | 71 |
| MSP2_ADSB_VEHICLE_LIST.icao  | nothing, not even request.to | 2 | ADSB_VEHICLE.ICAO_address | 80 |
| MSP_CALIBRATION_DATA.magGainZ Raw ADC | nothing, not even sensor.azimuth | 3 | SENSOR_OFFSETS.mag_ofs_z | 80 |
| MSP_PID_ADVANCED.accelLimitYaw dps / 10 | nothing, not even attitude.yaw | 16 | CONTROL_SYSTEM_STATE.yaw_rate rad/s | 67 |
| MSP2_INAV_SAFEHOME.safehomeIndex  | nothing, not even remarks.to | 2 | CAMERA_FEEDBACK.img_idx | 80 |
| MSP2_INAV_FW_APPROACH.approachIndex Index | nothing, not even remarks.to | 2 | CAMERA_FEEDBACK.img_idx | 80 |
| MSP2_INAV_GEOZONE.geozoneIndex  | nothing, not even remarks.to | 2 | CAMERA_FEEDBACK.img_idx | 80 |
| MSP2_INAV_FULL_LOCAL_POSE.localPositionUp cm | nothing, not even vertex.lat | 2 | SET_HOME_POSITION.z m | 80 |
| MSP_ANALOG.mAhDrawn mAh | nothing, not even image.size | 0 | BATTERY_INFO.full_charge_capacity Ah | 81 |
| MSP2_INAV_SET_AUX_RC.channelData PWM (encoded) | nothing, not even contact.modulation | 3 | RADIO_RC_CHANNELS.channels | 78 |
| MSP_FW_CONFIG.maxDiveAngle degrees | nothing, not even track.slope | 10 | GIMBAL_MANAGER_INFORMATION.pitch_max rad | 70 |
| MSP_NAV_POSHOLD.maxAutoClimbRate cm/s | nothing, not even spin.roll | 2 | HIGH_LATENCY2.climb_rate dm/s | 79 |
| MSP_WP_GETINFO.waypointCount  | nothing, not even image.bands | 0 | TRAJECTORY_REPRESENTATION_WAYPOINTS.valid_points | 81 |
| MSP_VOLTAGE_METER_CONFIG.vbatMaxCell 0.1V | nothing, not even contact.freq | 0 | SMART_BATTERY_INFO.charging_maximum_voltage mV | 80 |
| MSP_BATTERY_STATE.batteryState Enum | nothing, not even request.notify | 0 | SENS_BATMON.SoC | 80 |
| MSP_SET_SERVO_MIX_RULE.targetChannel Index | nothing, not even image.bands | 0 | SERVO_OUTPUT_RAW.servo8_raw us | 80 |
| MSP2_INAV_ANALOG.vbat 0.01V | nothing, not even image.height | 0 | BATTERY_STATUS_V2.voltage V | 80 |
| MSP2_INAV_SET_SERVO_MIXER.targetChannel  | nothing, not even image.bands | 0 | SERVO_OUTPUT_RAW.servo8_raw us | 80 |
| MSP2_INAV_ESC_RPM.escRpm RPM | nothing, not even ellipse.major | 0 | ESC_TELEMETRY_5_TO_8.rpm rpm | 80 |
| MSP2_INAV_LOCAL_TARGET.posX cm | nothing, not even vertex.lon | 0 | CONTROL_SYSTEM_STATE.x_pos m | 80 |
| MSP_ALTITUDE.variometer cm/s | nothing, not even track.slope | 10 | WIND_COV.vert_accuracy m/s | 70 |
| MSP2_INAV_FLIGHT_AXIS_ANGLE_OVERRIDE.angleTargetRoll deci-degrees | nothing, not even image.fov | 15 | ATTITUDE.roll rad | 65 |
| MSP2_INAV_FLIGHT_AXIS_ANGLE_OVERRIDE.angleTargetPitch deci-degrees | nothing, not even image.fov | 15 | ATTITUDE.roll rad | 65 |
| MSP2_INAV_SET_CUSTOM_OSD_ELEMENTS.elementText  | nothing, not even image.size | 9 | LED_CONTROL.custom_bytes | 72 |
| MSP2_INAV_CUSTOM_OSD_ELEMENT.partValue  | nothing, not even link.uid | 19 | MISSION_REQUEST_PARTIAL_LIST.target_component | 61 |
| MSP2_INAV_SET_CUSTOM_OSD_ELEMENTS.partValue  | nothing, not even link.uid | 19 | MISSION_REQUEST_PARTIAL_LIST.target_component | 61 |
| MSP_CALIBRATION_DATA.magGainY Raw ADC | nothing, not even ellipse.angle | 2 | SENSOR_OFFSETS.mag_ofs_y | 78 |
| MSP_SET_FW_CONFIG.loiterRadius cm | nothing, not even point.ce | 2 | FW_SOARING_DATA.LoiterRadius m | 78 |
| MSP_SET_VOLTAGE_METER_CONFIG.vbatMinCell 0.1V | nothing, not even image.mimecsv | 0 | SMART_BATTERY_INFO.resting_minimum_voltage mV | 80 |
| MSP_MISC.vbatMaxCell 0.1V | nothing, not even image.analysis | 0 | BATTERY_STATUS.voltages mV | 80 |
| MSP_GPSSVINFO.hdopUnitsDigit  | nothing, not even point.lat | 0 | GPS2_RAW.eph | 80 |
| MSP_SET_MISC.vbatMinCell 0.1V | nothing, not even image.mimecsv | 0 | SMART_BATTERY_INFO.resting_minimum_voltage mV | 80 |
| MSP_SERVO_MIX_RULES.targetChannel Index | nothing, not even attitude.roll | 0 | ACTUATOR_OUTPUT_STATUS.actuator | 80 |
| MSP2_INAV_SERVO_MIXER.targetChannel  | nothing, not even attitude.roll | 0 | ACTUATOR_OUTPUT_STATUS.actuator | 80 |
| MSP2_ADSB_VEHICLE_LIST.headingDeg deg | nothing, not even track.course | 12 | GPS_RAW_INT.cog cdeg | 68 |
| MSP2_SENSOR_BAROMETER.instance  | nothing, not even sensor.model | 6 | OPTICAL_FLOW_RAD.sensor_id | 73 |
| MSP2_COMMON_SET_SERIAL_CONFIG.gpsBaudIndex  | nothing, not even track.eSpeed | 2 | GPS_RTK.rtk_rate Hz | 78 |
| MSP2_COMMON_SET_MOTOR_MIXER.throttleWeight Scaled (0-4000) | nothing, not even image.quality | 0 | HIGH_LATENCY.throttle % | 79 |
| MSP2_INAV_DEBUG.debugValues  | nothing, not even contact.dsn | 0 | NAMED_VALUE_STRING.value | 79 |
| MSP2_INAV_EZ_TUNE_SET.axisRatio  | nothing, not even ellipse.angle | 10 | CONTROL_LOADING_AXIS.position deg | 69 |
| MSP_ALTITUDE.estimatedAltitude cm | nothing, not even vertex.lat | 17 | CAMERA_TRACKING_GEO_STATUS.alt m | 61 |
| MSP_RAW_IMU.magX Raw units | nothing, not even sensor.azimuth | 2 | SENSOR_OFFSETS.mag_ofs_x | 77 |
| MSP_BATTERY_STATE.vbatScaled 0.1V | nothing, not even ellipse.minor | 0 | BATTERY_STATUS.voltages mV | 78 |
| MSP2_INAV_GEOZONE.fenceAction  | nothing, not even event.access | 0 | FENCE_STATUS.breach_mitigation | 78 |
| MSP2_INAV_SET_GEOZONE.fenceAction  | nothing, not even event.access | 0 | FENCE_STATUS.breach_mitigation | 78 |
| MSP_UID.uid1  | nothing, not even event.uid | 20 | UAVCAN_NODE_INFO.hw_unique_id | 58 |
| MSP_SET_FAILSAFE_CONFIG.failsafeFWYawRate deg/s | nothing, not even attitude.yaw | 18 | TRAJECTORY_REPRESENTATION_WAYPOINTS.vel_yaw rad/s | 60 |
| MSP2_SENSOR_COMPASS.instance  | nothing, not even sensor.model | 6 | OPTICAL_FLOW_RAD.sensor_id | 72 |
| MSP2_SENSOR_AIRSPEED.instance  | nothing, not even sensor.model | 6 | OPTICAL_FLOW_RAD.sensor_id | 72 |
| MSP2_INAV_LOCAL_TARGET.velY cm/s | nothing, not even attitude.yaw | 9 | CONTROL_SYSTEM_STATE.y_vel m/s | 69 |
| MSP2_INAV_OPTICAL_FLOW.flowRateX degrees/s | nothing, not even spin.yaw | 7 | HIL_OPTICAL_FLOW.integrated_x rad | 72 |
| MSP_SET_FW_CONFIG.maxThrottle PWM | nothing, not even track.speed | 0 | VFR_HUD.throttle % | 78 |
| MSP2_INAV_OSD_ALARMS.imuTempMinAlarm degrees C | nothing, not even sensor.model | 0 | RAW_IMU.temperature cdegC | 78 |
| MSP2_INAV_ESC_TELEM.escData  | nothing, not even sensor.type | 0 | ESC_INFO.temperature cdegC | 78 |
| MSP2_INAV_ESC_SRXL2_STATUS.connected  | nothing, not even polyline.closed | 0 | ESC_EEPROM.esc_index | 78 |
| MSP_RAW_IMU.accZ ~1/512 G | nothing, not even sensor.roll | 1 | RAW_IMU.zacc | 77 |
| MSP_FAILSAFE_CONFIG.failsafeFWRollAngle deci-degrees | nothing, not even sensor.roll | 22 | STORM32_GIMBAL_MANAGER_INFORMATION.roll_max rad | 55 |
| MSP_ALTITUDE.baroAltitude cm | nothing, not even vertex.hae | 6 | OPEN_DRONE_ID_LOCATION.barometer_accuracy | 72 |
| MSP2_INAV_SET_MISC.rssiChannel Index | nothing, not even contact.modulation | 6 | RC_CHANNELS_OVERRIDE.chan1_raw us | 71 |
| MSP2_INAV_OSD_PREFERENCES.ahiReverseRoll  | nothing, not even sensor.roll | 23 | STORM32_GIMBAL_MANAGER_CORRECT_ROLL.roll rad | 54 |
| MSP2_INAV_OPTICAL_FLOW.bodyRateY degrees/s | nothing, not even spin.pitch | 9 | ATTITUDE_TARGET.body_yaw_rate rad/s | 68 |
| MSP_WP.action Enum | nothing, not even link.mime | 0 | MISSION_ITEM_INT.command | 76 |
| MSP_SET_WP.action Enum | nothing, not even link.mime | 0 | MISSION_ITEM_INT.command | 76 |
| MSP2_COMMON_GET_RADAR_GPS.poiAltitude cm | nothing, not even vertex.hae | 15 | AVSS_DRONE_POSITION.ground_alt m | 61 |
| MSP_RAW_IMU.accX ~1/512 G | nothing, not even sensor.roll | 2 | RAW_IMU.xacc | 74 |
| MSP_SENSOR_ALIGNMENT.opflowAlign  | nothing, not even event.opex | 2 | OPTICAL_FLOW_RAD.quality | 74 |
| MSP2_INAV_GET_LINK_STATS.uplinkLQ % | nothing, not even link.remarks | 2 | MLRS_RADIO_LINK_STATS.rx_LQ_rc c% | 74 |
| MSP2_COMMON_SET_MSP_RC_INFO.mode  | nothing, not even contact.freq | 2 | MLRS_RADIO_LINK_INFORMATION.mode_str | 74 |
| MSP_NAV_POSHOLD.maxManualClimbRate cm/s | nothing, not even spin.roll | 4 | HIGH_LATENCY.climb_rate m/s | 71 |
| MSP2_COMMON_SET_MSP_RC_LINK_STATS.rssiPercent % | nothing, not even contact.modulation | 1 | GSM_LINK_STATUS.rssi | 74 |
| MSP_CALIBRATION_DATA.accZeroZ Raw ADC | nothing, not even sensor.azimuth | 13 | RAW_IMU.zacc | 61 |
| MSP_RAW_IMU.gyroX deg/s | nothing, not even spin.yaw | 6 | SENSOR_OFFSETS.gyro_cal_x | 68 |
| MSP_SENSOR_ALIGNMENT.magAlign  | nothing, not even sensor.azimuth | 12 | SENSOR_OFFSETS.mag_ofs_z | 62 |
| MSP2_INAV_FULL_LOCAL_POSE.localVelocityUp cm/s | nothing, not even track.slope | 15 | POSITION_TARGET_LOCAL_NED.vz m/s | 60 |
| MSP_FW_CONFIG.maxClimbAngle degrees | nothing, not even attitude.pitch | 6 | GIMBAL_MANAGER_INFORMATION.pitch_max rad | 68 |
| MSP_RC_TUNING.rcYawExpo  | nothing, not even attitude.yaw | 31 | nothing, not even MANUAL_SETPOINT.yaw rad/s | 43 |
| MSP_SIMULATOR.gpsAlt  | nothing, not even vertex.hae | 16 | BATTLE_DAMAGE_ASSESSMENT.alt m | 58 |
| MSP2_INAV_GEOZONE.isSeaLevelRef  | nothing, not even vertex.lat | 6 | CAMERA_FEEDBACK.alt_rel m | 68 |
| MSP2_ADSB_WARNING_VEHICLE_ICAO.icao  | nothing, not even contact.callsign | 2 | ADSB_VEHICLE.ICAO_address | 72 |
| MSP2_INAV_OSD_SET_LAYOUT_ITEM.layoutIndex Index | nothing, not even image.bands | 0 | OSD_PARAM_CONFIG.osd_index | 74 |
| MSP2_INAV_OSD_ALARMS.imuTempMaxAlarm degrees C | nothing, not even sensor.model | 0 | RAW_IMU.temperature cdegC | 74 |
| MSP2_INAV_SET_LOCAL_TARGET.posZ cm | nothing, not even sensor.azimuth | 0 | CONTROL_SYSTEM_STATE.z_pos m | 74 |
| MSP2_COMMON_SET_MSP_RC_LINK_STATS.downlinkLQ % | nothing, not even image.quality | 2 | SATCOM_LINK_STATUS.signal_quality | 71 |
| MSP2_INAV_OSD_SET_LAYOUT_ITEM.itemIndex Index | nothing, not even event.uid | 2 | OSD_PARAM_SHOW_CONFIG.osd_index | 71 |
| MSP2_COMMON_SERIAL_CONFIG.gpsBaudIndex  | nothing, not even track.eSpeed | 2 | GPS_RTK.rtk_rate Hz | 71 |
| MSP_RAW_IMU.accY ~1/512 G | nothing, not even sensor.roll | 2 | RAW_IMU.yacc | 70 |
| MSP_SET_HEAD.heading degrees | nothing, not even track.course | 6 | NAV_CONTROLLER_OUTPUT.nav_bearing deg | 67 |
| MSP2_INAV_OPTICAL_FLOW.flowRateY degrees/s | nothing, not even spin.yaw | 6 | HIL_OPTICAL_FLOW.integrated_y rad | 66 |
| MSP2_INAV_LOGIC_CONDITIONS.enabled  | nothing, not even image.analysis | 6 | MISSION_ITEM_INT.current | 66 |
| MSP2_INAV_OSD_LAYOUTS.itemIndex  | nothing, not even event.uid | 2 | OSD_PARAM_CONFIG.osd_index | 70 |
| MSP2_INAV_OSD_UPDATE_POSITION.itemIndex Index | nothing, not even event.uid | 2 | OSD_PARAM_CONFIG.osd_index | 70 |
| MSP2_COMMON_SET_MSP_RC_INFO.band  | nothing, not even contact.modulation | 4 | MLRS_RADIO_LINK_INFORMATION.band_str | 68 |
| MSP_RAW_IMU.gyroY deg/s | nothing, not even attitude.yaw | 7 | AHRS.omegaIy rad/s | 65 |
| MSP2_INAV_LOCAL_TARGET.velX cm/s | nothing, not even track.speed | 11 | CONTROL_SYSTEM_STATE.x_vel m/s | 60 |
| MSP_COMP_GPS.distanceToHome meters | nothing, not even point.lat | 3 | HIGH_LATENCY2.target_distance dam | 69 |
| MSP_SET_FW_CONFIG.minThrottle PWM | nothing, not even track.speed | 0 | VFR_HUD.throttle % | 71 |
| MSP_NAV_STATUS.activeWpAction  | nothing, not even request.notify | 0 | MISSION_ITEM.command | 71 |
| MSP_RTH_AND_LAND_CONFIG.rthAltitude cm | nothing, not even vertex.hae | 10 | TARGET_ABSOLUTE.alt m | 61 |
| MSP_FC_VARIANT.fcVariantIdentifier  | nothing, not even link.uid | 6 | UAVIONIX_ADSB_OUT_CFG_FLIGHTID.flight_id | 65 |
| MSP_SET_LED_STRIP_CONFIG.ledIndex  | nothing, not even image.bands | 2 | LED_STRIP_STATE.index | 69 |
| MSP2_INAV_SET_LED_STRIP_CONFIG_EX.ledIndex  | nothing, not even image.bands | 2 | LED_STRIP_STATE.index | 69 |
| MSP_SIMULATOR.gpsLon  | nothing, not even point.lon | 19 | BATTLE_DAMAGE_ASSESSMENT.lon degE7 | 52 |
| MSP_SIMULATOR.gpsVelD  | nothing, not even spin.roll | 2 | AIRSPEED_AUTOCAL.vz m/s | 69 |
| MSP2_INAV_LOCAL_TARGET.posY cm | nothing, not even attitude.yaw | 2 | CONTROL_SYSTEM_STATE.y_pos m | 69 |
| MSP_BATTERY_STATE.vbatActual 0.01V | nothing, not even image.height | 0 | SENS_BATMON.voltage mV | 70 |
| MSP_STATUS_EX.sensorStatus Bitmask | nothing, not even sensor.model | 3 | AIS_VESSEL.flags | 68 |
| MSP2_INAV_STATUS.sensorStatus Bitmask | nothing, not even sensor.model | 3 | AIS_VESSEL.flags | 68 |
| MSP_SIMULATOR.gpsLat  | nothing, not even point.lat | 19 | BATTLE_DAMAGE_ASSESSMENT.lat degE7 | 52 |
| MSP2_INAV_LOGIC_CONDITIONS_SINGLE.enabled  | nothing, not even image.analysis | 7 | MISSION_ITEM_INT.current | 64 |
| MSP_LED_STRIP_MODECOLOR.colorIndex  | nothing, not even image.bands | 9 | LED_STRIP_STATE.index | 61 |
| MSP_BOARD_INFO.hardwareRevision  | nothing, not even image.analysis | 2 | UAVCAN_NODE_INFO.hw_version_major | 68 |
| MSP_CALIBRATION_DATA.magGainX Raw ADC | nothing, not even ellipse.angle | 2 | SET_MAG_OFFSETS.mag_ofs_x | 68 |
| MSP_RC_TUNING.throttleMid  | nothing, not even spin.roll | 0 | EFI_STATUS.throttle_position % | 70 |
| MSP2_SENSOR_OPTIC_FLOW.motionX  | nothing, not even event.opex | 0 | OPTICAL_FLOW_RAD.integration_time_us us | 70 |
| MSP2_INAV_RATE_PROFILE.throttleMid  | nothing, not even spin.roll | 0 | EFI_STATUS.throttle_position % | 70 |
| MSP_SET_FAILSAFE_CONFIG.failsafeFWRollAngle deci-degrees | nothing, not even sensor.roll | 17 | AHRS3.roll rad | 52 |
| MSP2_INAV_SET_CRUISE_HEADING.heading_centidegrees centidegrees | nothing, not even track.course | 15 | VFR_HUD.heading deg | 54 |
| MSP_CURRENT_METER_CONFIG.type Enum | nothing, not even sensor.type | 9 | SENS_POWER.adc121_cs1_amp A | 61 |
| MSP_SET_SERVO_CONFIGURATION.rate % | nothing, not even spin.yaw | 2 | SERVO_OUTPUT_RAW.servo10_raw us | 68 |
| MSP_ADVANCED_CONFIG.motorPwmRate Hz | nothing, not even spin.yaw | 4 | LOWEHEISER_GOV_EFI.efi_rpm rpm | 65 |
| MSP2_INAV_SET_GLOBAL_TARGET.altitudeTarget cm | nothing, not even vertex.hae | 4 | TARGET_ABSOLUTE.alt m | 65 |
| MSP_CALIBRATION_DATA.accGainZ Raw ADC | nothing, not even sensor.roll | 0 | RAW_IMU.zacc | 69 |
| MSP2_COMMON_SET_MSP_RC_LINK_STATS.uplinkLQ % | nothing, not even image.resolution | 0 | SATCOM_LINK_STATUS.signal_quality | 69 |
| MSP2_INAV_SET_MISC.vbatMinCell 0.01V | nothing, not even image.mimecsv | 0 | SMART_BATTERY_INFO.resting_minimum_voltage mV | 69 |
| MSP2_INAV_SET_BATTERY_CONFIG.vbatMinCell 0.01V | nothing, not even image.mimecsv | 0 | SMART_BATTERY_INFO.resting_minimum_voltage mV | 69 |
| MSP2_INAV_LOGIC_CONDITIONS.flags Bitmask | nothing, not even image.analysis | 3 | HIL_ACTUATOR_CONTROLS.flags | 66 |
| MSP2_INAV_SET_LOGIC_CONDITIONS.flags Bitmask | nothing, not even image.analysis | 3 | HIL_ACTUATOR_CONTROLS.flags | 66 |
| MSP2_INAV_LOGIC_CONDITIONS_SINGLE.flags Bitmask | nothing, not even image.analysis | 3 | HIL_ACTUATOR_CONTROLS.flags | 66 |
| MSP2_INAV_MIXER.reserved1  | nothing, not even attitude.yaw | 21 | nothing, not even GIMBAL_MANAGER_INFORMATION.yaw_max rad | 48 |
| MSP_LED_STRIP_MODECOLOR.modeIndex  | nothing, not even image.bands | 6 | LED_STRIP_STATE.following_flight_mode | 63 |
| MSP_UID.uid2  | nothing, not even event.uid | 26 | nothing, not even UAVCAN_NODE_INFO.hw_unique_id | 43 |
| MSP2_INAV_RATE_PROFILE.stabRollRate  | nothing, not even sensor.roll | 14 | NAV_CONTROLLER_OUTPUT.nav_roll deg | 55 |
| MSP2_INAV_SET_GEOZONE.isSeaLevelRef  | nothing, not even vertex.hae | 4 | UTM_GLOBAL_POSITION.alt mm | 64 |
| MSP_GPSSTATISTICS.lastMessageDt ms | nothing, not even event.time | 2 | GPS_INPUT.time_week_ms ms | 67 |
| MSP_SET_VOLTAGE_METER_CONFIG.vbatMaxCell 0.1V | nothing, not even contact.freq | 0 | BATTERY_STATUS.voltages mV | 69 |
| MSP_SET_MISC.vbatMaxCell 0.1V | nothing, not even contact.freq | 0 | BATTERY_STATUS.voltages mV | 69 |
| MSP2_INAV_SET_RATE_PROFILE.manualPitchRate  | nothing, not even spin.roll | 2 | MANUAL_SETPOINT.pitch rad/s | 66 |
| MSP2_INAV_GEOZONE_VERTEX.radius cm | nothing, not even point.ce | 7 | TARGET_SET_COORD.radius m | 61 |
| MSP_FW_CONFIG.maxThrottle PWM | nothing, not even spin.roll | 3 | VFR_HUD.throttle % | 65 |
| MSP_MISC.rssiChannel Index | nothing, not even contact.modulation | 3 | MLRS_RADIO_LINK_STATS.rx_rssi2 | 65 |
| MSP2_INAV_FLIGHT_AXIS_ANGLE_OVERRIDE.overrideMask Bitmask | nothing, not even sensor.roll | 16 | MANUAL_CONTROL.t | 52 |
| MSP2_INAV_FLIGHT_AXIS_RATE_OVERRIDE.overrideMask Bitmask | nothing, not even sensor.roll | 16 | MANUAL_CONTROL.t | 52 |
| MSP_SET_OSD_CONFIG.altAlarm meters | nothing, not even vertex.hae | 11 | RANGING_BEACON.alt m | 57 |
| MSP_STATUS.sensorStatus Bitmask | nothing, not even sensor.model | 7 | SYS_STATUS.onboard_control_sensors_present_extended | 61 |
| MSP_SET_SENSOR_ALIGNMENT.magAlign  | nothing, not even ellipse.angle | 7 | MAG_CAL_PROGRESS.compass_id | 61 |
| MSP2_COMMON_SET_MSP_RC_LINK_STATS.uplinkRSSI_dBm -dBm | nothing, not even contact.modulation | 0 | GSM_LINK_STATUS.rssi | 68 |
| MSP2_SENSOR_OPTIC_FLOW.motionY  | nothing, not even attitude.eYaw | 0 | OPTICAL_FLOW_RAD.integration_time_us us | 68 |
| MSP_RX_CONFIG.midRc PWM | nothing, not even sensor.range | 1 | RADIO_RC_CHANNELS.channels | 67 |
| MSP2_INAV_FLIGHT_AXIS_RATE_OVERRIDE.rateTargetRoll deg/s | nothing, not even spin.yaw | 1 | PID_TUNING.desired | 67 |
| MSP2_INAV_FLIGHT_AXIS_RATE_OVERRIDE.rateTargetPitch deg/s | nothing, not even spin.yaw | 1 | PID_TUNING.desired | 67 |
| MSP2_INAV_FLIGHT_AXIS_RATE_OVERRIDE.rateTargetYaw deg/s | nothing, not even spin.yaw | 1 | PID_TUNING.desired | 67 |
| MSP_RSSI_CONFIG.rssiChannel  | nothing, not even contact.modulation | 6 | MLRS_RADIO_LINK_STATS.rx_rssi2 | 61 |
| MSP_FAILSAFE_CONFIG.failsafeFWPitchAngle deci-degrees | nothing, not even attitude.yaw | 6 | GIMBAL_MANAGER_SET_PITCHYAW.pitch rad | 61 |
| MSP_PID_ADVANCED.accelLimitRollPitch dps / 10 | nothing, not even sensor.roll | 6 | CONTROL_SYSTEM_STATE.roll_rate rad/s | 61 |
| MSP_SENSOR_CONFIG.opflowHardware  | nothing, not even sensor.type | 6 | OPTICAL_FLOW_RAD.quality | 61 |
| MSP_SET_MISC.magDeclination 0.1 degrees | nothing, not even vertex.lat | 6 | SENSOR_OFFSETS.mag_declination rad | 61 |
| MSP2_INAV_SET_MISC.magDeclination 0.1 degrees | nothing, not even vertex.lat | 6 | SENSOR_OFFSETS.mag_declination rad | 61 |
| MSP2_INAV_CUSTOM_OSD_ELEMENT.elementText  | nothing, not even image.size | 6 | LED_CONTROL.custom_bytes | 61 |
| MSP_BOARD_INFO.targetNameLength  | nothing, not even contact.hostname | 2 | BATTLE_DAMAGE_ASSESSMENT.target_name | 65 |
| MSP_CALIBRATION_DATA.accGainY Raw ADC | nothing, not even sensor.roll | 2 | RAW_IMU.yacc | 65 |
| MSP_FW_CONFIG.minThrottle PWM | nothing, not even spin.roll | 2 | VFR_HUD.throttle % | 65 |
| MSP_IDENT.Platform Capability Bitmask | nothing, not even image.analysis | 2 | AUTOPILOT_VERSION.capabilities | 65 |
| MSP_RC_TUNING.throttleExpo  | nothing, not even event.opex | 2 | LOWEHEISER_GOV_EFI.throttle % | 65 |
| MSP_STATUS_EX.activeModesLow Bitmask | nothing, not even image.reason | 2 | HIGH_LATENCY.base_mode | 65 |
| MSP2_INAV_RATE_PROFILE.throttleExpo  | nothing, not even event.opex | 2 | LOWEHEISER_GOV_EFI.throttle % | 65 |
| MSP_SIMULATOR.simulatorFlags_t Bitmask | nothing, not even image.reason | 0 | HIL_ACTUATOR_CONTROLS.flags | 67 |
| MSP_SIMULATOR.vbat  | nothing, not even vertex.hae | 0 | BATTERY_STATUS.voltages mV | 67 |
| MSP_CALIBRATION_DATA.accGainX Raw ADC | nothing, not even sensor.roll | 2 | RAW_IMU.xacc | 65 |
| MSP2_COMMON_SET_SERIAL_CONFIG.functionMask Bitmask | nothing, not even image.analysis | 2 | HIL_ACTUATOR_CONTROLS.flags | 64 |
| MSP_GPSSTATISTICS.packetCount Count | nothing, not even image.georegistered | 0 | ESC_INFO.counter | 67 |
| MSP_FW_CONFIG.cruiseThrottle PWM | nothing, not even spin.roll | 6 | VFR_HUD.throttle % | 60 |
| MSP2_COMMON_SERIAL_CONFIG.functionMask Bitmask | nothing, not even image.analysis | 6 | HIL_ACTUATOR_CONTROLS.flags | 60 |
| MSP2_INAV_SET_TEMP_SENSOR_CONFIG.type  | nothing, not even sensor.type | 42 | nothing, not even SENSORPOD_STATUS.cpu_temp degC | 24 |
| MSP2_ADSB_VEHICLE.icao  | nothing, not even request.to | 6 | ADSB_VEHICLE.ICAO_address | 60 |
| MSP_SIMULATOR.gpsSpeed  | nothing, not even spin.roll | 4 | GPS2_RAW.vel cm/s | 62 |
| MSP_GPSSTATISTICS.timeouts Count | nothing, not even event.time | 2 | GPS2_RTK.rtk_rate Hz | 64 |
| MSP2_INAV_TEMPERATURES.temperature 0.1°C | nothing, not even sensor.roll | 2 | SENS_POWER.adc121_cs1_amp A | 64 |
| MSP2_INAV_OPTICAL_FLOW.quality 0-255 | nothing, not even image.quality | 4 | OPTICAL_FLOW_RAD.quality | 61 |
| MSP2_INAV_EZ_TUNE.axisRatio  | nothing, not even ellipse.angle | 4 | CONTROL_SYSTEM_STATE.pitch_rate rad/s | 61 |
| MSP2_INAV_SET_LOGIC_CONDITIONS.enabled  | nothing, not even image.analysis | 2 | MISSION_ITEM_INT.current | 64 |
| MSP_SET_CALIBRATION_DATA.accGainY Raw ADC | nothing, not even sensor.roll | 4 | RAW_IMU.yacc | 61 |
| MSP_MOTOR.motorOutputs PWM | nothing, not even track.slope | 0 | ACTUATOR_OUTPUT_STATUS.actuator | 65 |
| MSP_WP.flag Bitmask | nothing, not even image.georegistered | 0 | HIL_ACTUATOR_CONTROLS.flags | 65 |
| MSP_BATTERY_STATE.mAhDrawn mAh | nothing, not even image.size | 0 | BATTERY_STATUS_V2.capacity_consumed Ah | 65 |
| MSP_DEBUG.debugValues  | nothing, not even event.start | 0 | NAMED_VALUE_STRING.value | 65 |
| MSP2_COMMON_SETTING_INFO.minValue  | nothing, not even image.quality | 0 | NAMED_VALUE_INT.value | 65 |
| MSP2_COMMON_SETTING_INFO.settingIndex  | nothing, not even attitude.roll | 0 | PARAM_EXT_VALUE.param_index | 65 |
| MSP2_INAV_STATUS.armingFlags Bitmask | nothing, not even image.reason | 0 | HEARTBEAT.custom_mode | 65 |
| MSP2_INAV_ANALOG.batteryFlags Bitmask | nothing, not even image.bands | 0 | BATTERY_STATUS_V2.state_of_charge % | 65 |
| MSP2_INAV_ANALOG.mAhDrawn mAh | nothing, not even image.size | 0 | BATTERY_STATUS_V2.capacity_consumed Ah | 65 |
| MSP2_INAV_SET_MISC.vbatMaxCell 0.01V | nothing, not even image.mimecsv | 0 | BATTERY_STATUS.voltages mV | 65 |
| MSP2_INAV_BATTERY_CONFIG.vbatCellDetect 0.01V | nothing, not even image.analysis | 0 | BATTERY_STATUS.voltages_ext mV | 65 |
| MSP2_INAV_SET_BATTERY_CONFIG.vbatMaxCell 0.01V | nothing, not even image.mimecsv | 0 | BATTERY_STATUS.voltages mV | 65 |
| MSP2_INAV_SET_TEMP_SENSOR_CONFIG.osdSymbol  | nothing, not even event.opex | 0 | OSD_PARAM_CONFIG.osd_index | 65 |
| MSP2_INAV_GET_LINK_STATS.uplinkSNR dB | nothing, not even image.resolution | 0 | CELLULAR_STATUS.sinr dB | 65 |
| MSP2_INAV_SET_GVAR.gvarIndex Index | nothing, not even event.uid | 0 | DEBUG.ind | 65 |
| MSP_BOXNAMES.boxNamesString  | nothing, not even remarks.source | 3 | AVAILABLE_MODES.mode_name | 62 |
| MSP2_ADSB_VEHICLE_LIST.callsignLength  | nothing, not even contact.callsign | 7 | AIS_VESSEL.callsign | 58 |
| MSP_MISC.gpsType Enum | nothing, not even image.georegistered | 2 | GPS_RAW_INT.fix_type | 62 |
| MSP2_INAV_MISC.gpsType Enum | nothing, not even image.georegistered | 2 | GPS_RAW_INT.fix_type | 62 |
| MSP_SET_MISC.rssiChannel Index | nothing, not even contact.modulation | 6 | RC_CHANNELS_OVERRIDE.chan1_raw us | 58 |
| MSP_SET_RTC.seconds Seconds | nothing, not even event.time | 6 | NAV_FILTER_BIAS.usec | 58 |
| MSP2_SENSOR_GPS.instance  | nothing, not even sensor.model | 2 | GPS_INPUT.gps_id | 62 |
| MSP_SIMULATOR.stabilizedThrottle  | nothing, not even spin.roll | 4 | EFI_STATUS.throttle_position % | 60 |
| MSP_SET_CALIBRATION_DATA.accGainX Raw ADC | nothing, not even sensor.roll | 2 | RAW_IMU.xacc | 61 |
| MSP_SET_VTX_CONFIG.channel  | nothing, not even contact.modulation | 2 | RC_CHANNELS_OVERRIDE_V2.active_mask | 61 |
| MSP_TX_INFO.rssiSource  | nothing, not even remarks.source | 2 | GSM_LINK_STATUS.rssi | 61 |
| MSP_SET_RC_TUNING.pitchRate  | nothing, not even spin.roll | 2 | MANUAL_SETPOINT.pitch rad/s | 61 |
| MSP2_INAV_BATTERY_CONFIG.cellCount Count | nothing, not even image.bands | 2 | SMART_BATTERY_INFO.cells_in_series | 61 |
| MSP2_INAV_SET_RATE_PROFILE.stabPitchRate  | nothing, not even spin.roll | 2 | MANUAL_SETPOINT.pitch rad/s | 61 |
| MSP2_INAV_TEMP_SENSOR_CONFIG.type  | nothing, not even sensor.type | 31 | nothing, not even RAW_PRESSURE.temperature | 33 |
| MSP_POSITION_ESTIMATION_CONFIG.minSats Count | nothing, not even image.georegistered | 2 | GPS2_RAW.dgps_numch | 61 |
| MSP2_COMMON_SETTING_INFO.settingName  | nothing, not even contact.hostname | 2 | TARGET_BOX_COORD.target_set_name | 61 |
| MSP2_INAV_TIMESYNC.timeNs ns | nothing, not even spin.roll | 2 | COMMAND_LONG_STAMPED.vehicle_timestamp | 61 |
| MSP2_BLACKBOX_CONFIG.blackboxIncludeFlags  | nothing, not even event.access | 2 | AIS_VESSEL.flags | 61 |
| MSP2_INAV_GET_LINK_STATS.uplinkRSSI_dBm -dBm | nothing, not even contact.freq | 2 | GSM_LINK_STATUS.rssi | 61 |
| MSP2_INAV_SET_AUX_RC.definitionByte  | nothing, not even contact.modulation | 9 | RC_CHANNELS_OVERRIDE_V2.active_mask | 54 |
| MSP2_INAV_MISC.vbatCellDetect 0.01V | nothing, not even image.analysis | 2 | BATTERY_STATUS.voltages_ext mV | 61 |
| MSP_NAV_POSHOLD.maxManualSpeed cm/s | nothing, not even track.speed | 7 | GPS2_RAW.vel cm/s | 56 |
| MSP_SIMULATOR.stabilizedPitch  | nothing, not even attitude.pitch | 15 | nothing, not even MANUAL_SETPOINT.pitch rad/s | 47 |
| MSP_SET_OSD_CONFIG.capAlarm mAh/mWh | nothing, not even image.size | 0 | BATTERY_INFO.full_charge_capacity Ah | 62 |
| MSP2_SENSOR_GPS.groundCourse deg * 100 | nothing, not even point.lon | 1 | ADSB_VEHICLE.heading cdeg | 61 |
| MSP2_COMMON_SET_MOTOR_MIXER.pitchWeight Scaled (0-4000) | nothing, not even attitude.pitch | 9 | MANUAL_SETPOINT.pitch rad/s | 52 |
| MSP_RAW_GPS.groundCourse deci-degrees | nothing, not even track.eCourse | 2 | AIS_VESSEL.COG cdeg | 60 |
| MSP_WP.param1 Varies | nothing, not even link.type | 0 | PARAM_EXT_VALUE.param_value | 61 |
| MSP_WP.param3 Varies | nothing, not even link.type | 0 | COMMAND_LONG.param3 | 61 |
| MSP_SET_SERVO_CONFIGURATION.servoIndex Index | nothing, not even attitude.roll | 0 | SERVO_OUTPUT_RAW.servo8_raw us | 61 |
| MSP_SET_SERVO_CONFIGURATION.middle PWM | nothing, not even ellipse.angle | 0 | SERVO_OUTPUT_RAW.servo3_raw us | 61 |
| MSP2_INAV_MISC.capacityUnit Enum | nothing, not even image.resolution | 0 | BATTERY_INFO.full_charge_capacity Ah | 61 |
| MSP2_INAV_BATTERY_CONFIG.vbatSource Enum | nothing, not even remarks.source | 0 | BATTERY_INFO.nominal_voltage V | 61 |
| MSP2_INAV_BATTERY_CONFIG.vbatWarningCell 0.01V | nothing, not even request.authority | 0 | BATTERY_STATUS.voltages_ext mV | 61 |
| MSP2_INAV_BATTERY_CONFIG.capacityUnit Enum | nothing, not even image.resolution | 0 | BATTERY_INFO.full_charge_capacity Ah | 61 |
| MSP_SIMULATOR.gpsNumSat  | nothing, not even image.georegistered | 0 | GPS_INPUT.satellites_visible | 61 |
| MSP2_INAV_SET_SERVO_CONFIG.servoIndex Index | nothing, not even attitude.roll | 0 | SERVO_OUTPUT_RAW.servo8_raw us | 61 |
| MSP2_INAV_SET_WP_INDEX.wp_index - | nothing, not even point.lat | 0 | HIGH_LATENCY2.wp_num | 61 |
| MSP_SET_LED_STRIP_MODECOLOR.colorIndex  | nothing, not even image.bands | 8 | LED_STRIP_STATE.index | 53 |
| MSP_SET_OSD_CONFIG.rssiAlarm % | nothing, not even contact.freq | 2 | RADIO_STATUS.remnoise | 60 |
| MSP_SET_RC_DEADBAND.throttleDeadband PWM | nothing, not even event.qos | 0 | HIL_CONTROLS.throttle | 61 |
| MSP2_INAV_SET_MISC.capacityUnit Enum | nothing, not even contact.freq | 0 | BATTERY_STATUS_V2.state_of_charge % | 61 |
| MSP2_INAV_SET_BATTERY_CONFIG.capacityUnit Enum | nothing, not even contact.freq | 0 | BATTERY_STATUS_V2.state_of_charge % | 61 |
| MSP_RTH_AND_LAND_CONFIG.landMaxAltVspd cm/s | nothing, not even spin.roll | 6 | GLOBAL_POSITION_INT.vz cm/s | 55 |
| MSP_LED_STRIP_CONFIG.legacyLedConfig  | nothing, not even image.reason | 2 | LED_CONTROL.pattern | 58 |
| MSP_LED_STRIP_MODECOLOR.directionOrSpecialIndex  | nothing, not even sensor.north | 2 | LED_STRIP_STATE.index | 58 |
| MSP_SET_LED_STRIP_MODECOLOR.directionOrSpecialIndex  | nothing, not even sensor.north | 2 | LED_STRIP_STATE.index | 58 |
| MSP2_INAV_SET_SERVO_CONFIG.max PWM | nothing, not even request.notify | 2 | SERVO_OUTPUT_RAW.servo10_raw us | 58 |
| MSP_WP.param2 Varies | nothing, not even link.type | 0 | COMMAND_LONG.param2 | 60 |
| MSP2_INAV_MISC.vbatSource Enum | nothing, not even remarks.source | 0 | BATTERY_INFO.nominal_voltage V | 60 |
| MSP2_INAV_OSD_ALARMS.rssiAlarm % | nothing, not even contact.freq | 0 | RADIO_STATUS.remnoise | 60 |
| MSP_SET_RTH_AND_LAND_CONFIG.rthAltitude cm | nothing, not even vertex.hae | 3 | HIGH_LATENCY2.target_altitude m | 57 |
| MSP2_INAV_SET_GEOZONE.vertexCount  | nothing, not even polyline.closed | 7 | TRAJECTORY_REPRESENTATION_BEZIER.valid_points | 52 |
| MSP2_INAV_SET_GLOBAL_TARGET.loiterRadius cm | nothing, not even point.ce | 0 | FW_SOARING_DATA.LoiterRadius m | 60 |
| MSP_CALIBRATION_DATA.accZeroY Raw ADC | nothing, not even sensor.azimuth | 7 | RAW_IMU.yacc | 52 |
| MSP_LED_COLORS.value  | nothing, not even image.bands | 7 | ILLUMINATOR_STATUS.brightness % | 52 |
| MSP_SET_LED_COLORS.value  | nothing, not even image.bands | 7 | ILLUMINATOR_STATUS.brightness % | 52 |
| MSP_SET_FW_CONFIG.cruiseThrottle PWM | nothing, not even spin.roll | 1 | VFR_HUD.throttle % | 58 |
| MSP2_INAV_OSD_ALARMS.altAlarm meters | nothing, not even vertex.hae | 11 | nothing, not even RANGING_BEACON.alt m | 47 |
| MSP_SET_OSD_CONFIG.negAltAlarm meters | nothing, not even vertex.hae | 6 | RANGING_BEACON.alt_type | 52 |
| MSP2_INAV_STATUS.activeModes Bitmask | nothing, not even image.reason | 6 | HIL_ACTUATOR_CONTROLS.flags | 52 |
| MSP2_INAV_DRONECAN_ASYNC_RESULT.seq  | nothing, not even request.authority | 6 | SECURE_COMMAND_REPLY.sequence | 52 |
| MSP2_INAV_FW_APPROACH.landHeading1 degrees | nothing, not even ellipse.angle | 6 | NAV_CONTROLLER_OUTPUT.nav_bearing deg | 52 |
| MSP_SET_FAILSAFE_CONFIG.failsafeThrottleLowDelay 0.1s | nothing, not even event.qos | 2 | HIL_CONTROLS.throttle | 57 |
| MSP2_INAV_SERVO_CONFIG.rate % (-125 to 125) | nothing, not even spin.yaw | 2 | SERVO_OUTPUT_RAW.servo5_raw us | 56 |
| MSP_VOLTAGE_METER_CONFIG.vbatScale Scale / 10 | nothing, not even track.eSlope | 0 | SENS_POWER.adc121_vspb_volt V | 58 |
| MSP_SET_FAILSAFE_CONFIG.failsafeThrottle PWM | nothing, not even event.qos | 0 | VFR_HUD.throttle % | 58 |
| MSP_SDCARD_SUMMARY.totalSpaceKB  | nothing, not even image.size | 18 | nothing, not even STORAGE_INFORMATION.total_capacity MiB | 40 |
| MSP_SET_VTX_CONFIG.bandChanOrFreq  | nothing, not even contact.modulation | 16 | nothing, not even MLRS_RADIO_LINK_INFORMATION.band_str | 42 |
| MSP_SET_RC_DEADBAND.yawDeadband PWM | nothing, not even attitude.yaw | 18 | nothing, not even POSITION_TARGET_LOCAL_NED.yaw rad | 40 |
| MSP2_INAV_SET_SERVO_CONFIG.middle PWM | nothing, not even ellipse.angle | 0 | SERVO_OUTPUT_RAW.servo3_raw us | 58 |
| MSP2_INAV_SET_RATE_PROFILE.manualRollRate  | nothing, not even sensor.roll | 3 | MANUAL_SETPOINT.roll rad/s | 55 |
| MSP2_INAV_SET_TEMP_SENSOR_CONFIG.address  | nothing, not even event.uid | 2 | HIL_OPTICAL_FLOW.sensor_id | 56 |
| MSP_NAV_STATUS.navError  | nothing, not even request.notify | 2 | AIS_VESSEL.navigational_status | 55 |
| MSP_STATUS_EX.cpuLoad % | nothing, not even image.size | 2 | ONBOARD_COMPUTER_STATUS.cpu_combined | 55 |
| MSP_SET_POSITION_ESTIMATION_CONFIG.minSats Count | nothing, not even point.lat | 4 | GPS2_RAW.vel cm/s | 52 |
| MSP2_INAV_SET_MISC.vbatSource Enum | nothing, not even image.mimecsv | 0 | BATTERY_INFO.nominal_voltage V | 57 |
| MSP2_INAV_SET_BATTERY_CONFIG.vbatSource Enum | nothing, not even image.mimecsv | 0 | BATTERY_INFO.nominal_voltage V | 57 |
| MSP2_INAV_NAV_TARGET.loiterRadius cm | nothing, not even point.ce | 0 | FW_SOARING_DATA.LoiterRadius m | 57 |
| MSP2_COMMON_SET_TZ.tz_offset minutes | nothing, not even vertex.lon | 2 | CAMERA_IMAGE_CAPTURED.time_utc us | 54 |
| MSP_CURRENT_METER_CONFIG.scale 0.1 mV/A | nothing, not even sensor.elevation | 0 | BATTERY_STATUS.current_battery cA | 56 |
| MSP_RC_TUNING.dynamicThrottlePID  | nothing, not even link.uid | 0 | EFI_STATUS.throttle_position % | 56 |
| MSP2_SENSOR_GPS.msTOW ms | nothing, not even event.time | 0 | OPEN_DRONE_ID_LOCATION.timestamp s | 56 |
| MSP2_INAV_SET_SERVO_CONFIG.rate % (-125 to 125) | nothing, not even track.speed | 0 | SERVO_OUTPUT_RAW.servo10_raw us | 56 |
| MSP_BUILD_INFO.buildTime  | nothing, not even event.time | 14 | nothing, not even COMPONENT_INFORMATION_BASIC.time_manufacture_s s | 43 |
| MSP_SET_FW_CONFIG.pitchToThrottle us/deg | nothing, not even spin.roll | 6 | VFR_HUD.throttle % | 50 |
| MSP_SET_CALIBRATION_DATA.accZeroX Raw ADC | nothing, not even sensor.roll | 0 | RAW_IMU.xacc | 56 |
| MSP_RC_TUNING.tpaBreakpoint  | nothing, not even event.qos | 0 | RADIO_CALIBRATION.throttle | 56 |
| MSP_MISC.failsafeThrottle PWM | nothing, not even event.qos | 0 | VFR_HUD.throttle % | 56 |
| MSP2_INAV_MISC.failsafeThrottle PWM | nothing, not even event.qos | 0 | VFR_HUD.throttle % | 56 |
| MSP2_INAV_ESC_TELEM.motorCount  | nothing, not even image.bands | 0 | WHEEL_DISTANCE.count | 56 |
| MSP_CALIBRATION_DATA.accZeroX Raw ADC | nothing, not even sensor.azimuth | 7 | nothing, not even RAW_IMU.xacc | 49 |
| MSP_SET_CALIBRATION_DATA.accGainZ Raw ADC | nothing, not even sensor.roll | 2 | RAW_IMU.zacc | 53 |
| MSP_STATUS.activeModesLow Bitmask | nothing, not even image.reason | 2 | HIL_ACTUATOR_CONTROLS.flags | 53 |
| MSP_ADVANCED_CONFIG.motorPwmProtocol Enum | nothing, not even image.type | 0 | SENS_MPPT.mppt3_pwm us | 55 |
| MSP_SET_MISC.gpsType Enum | nothing, not even image.georegistered | 0 | GPS2_RAW.fix_type | 55 |
| MSP2_INAV_SET_FW_APPROACH.landAlt cm | nothing, not even vertex.hae | 6 | nothing, not even OPEN_DRONE_ID_LOCATION.height m | 49 |
| MSP_SIMULATOR.imuRoll  | nothing, not even sensor.roll | 19 | nothing, not even WATER_DEPTH.roll rad | 36 |
| MSP_API_VERSION.mspProtocolVersion  | nothing, not even request.notify | 2 | V2_EXTENSION.message_type | 52 |
| MSP_SET_CALIBRATION_DATA.accZeroY Raw ADC | nothing, not even sensor.roll | 2 | RAW_IMU.yacc | 52 |
| MSP_SENSOR_STATUS.opflowStatus Enum | nothing, not even sensor.type | 2 | OPTICAL_FLOW_RAD.quality | 52 |
| MSP2_COMMON_PG_LIST.startIndex  | nothing, not even dxf.level | 0 | PARAM_EXT_VALUE.param_index | 55 |
| MSP2_INAV_BATTERY_CONFIG.vbatScale Scale | nothing, not even ellipse.extrude | 0 | SENS_BATMON.voltage mV | 55 |
| MSP_RC_DEADBAND.throttleDeadband PWM | nothing, not even event.stale | 0 | EFI_STATUS.throttle_position % | 54 |
| MSP_BATTERY_STATE.amperage 0.01A | nothing, not even image.size | 0 | LOWEHEISER_GOV_EFI.curr_batt A | 54 |
| MSP2_INAV_ANALOG.amperage 0.01A | nothing, not even image.size | 0 | LOWEHEISER_GOV_EFI.curr_batt A | 54 |
| MSP2_INAV_MISC.vbatWarningCell 0.01V | nothing, not even image.analysis | 0 | BATTERY_STATUS.voltages_ext mV | 54 |
| MSP_OSD_CHAR_WRITE.charData  | nothing, not even image.bands | 8 | nothing, not even ENCAPSULATED_DATA.data | 46 |
| MSP_CURRENT_METER_CONFIG.offset mV | nothing, not even sensor.elevation | 1 | BATTERY2.current_battery cA | 53 |
| MSP_SET_CALIBRATION_DATA.accZeroZ Raw ADC | nothing, not even sensor.azimuth | 2 | RAW_IMU.zacc | 52 |
| MSP_SERVO_CONFIGURATIONS.rate % (-100 to 100) | nothing, not even spin.yaw | 2 | SERVO_OUTPUT_RAW.servo2_raw us | 52 |
| MSP2_INAV_SET_MISC.gpsType Enum | nothing, not even image.georegistered | 2 | GPS_RAW_INT.fix_type | 52 |
| MSP2_INAV_SET_SERVO_CONFIG.min PWM | nothing, not even request.notify | 2 | SERVO_OUTPUT_RAW.servo1_raw us | 52 |
| MSP_POSITION_ESTIMATION_CONFIG.weightZGPSP Weight * 100 | nothing, not even point.lat | 6 | nothing, not even VICON_POSITION_ESTIMATE.z m | 48 |
| MSP_SET_VOLTAGE_METER_CONFIG.vbatWarningCell 0.1V | nothing, not even request.wilcoby | 0 | BATTERY_STATUS.voltages mV | 54 |
| MSP_SET_MISC.vbatWarningCell 0.1V | nothing, not even request.wilcoby | 0 | BATTERY_STATUS.voltages mV | 54 |
| MSP2_INAV_SET_GEOZONE.minAltitude cm | nothing, not even vertex.hae | 6 | nothing, not even OPEN_DRONE_ID_LOCATION.altitude_geodetic m | 48 |
| MSP_SET_CURRENT_METER_CONFIG.type Enum | nothing, not even sensor.type | 4 | nothing, not even BATTERY2.current_battery cA | 50 |
| MSP_COMP_GPS.gpsHeartbeat Boolean | nothing, not even image.georegistered | 7 | nothing, not even GNSS_INTEGRITY.authentication_state | 47 |
| MSP2_INAV_OSD_SET_ALARMS.timerAlarm seconds | nothing, not even event.time | 7 | nothing, not even FLIGHT_INFORMATION.arming_time_utc us | 47 |
| MSP_SONAR_ALTITUDE.rangefinderAltitude cm | nothing, not even sensor.elevation | 11 | nothing, not even ALTITUDE.altitude_terrain m | 42 |
| MSP2_COMMON_SET_SETTING.settingValue  | nothing, not even image.mime | 6 | nothing, not even LED_CONTROL.custom_len | 47 |
| MSP2_COMMON_SETTING_INFO.type  | nothing, not even event.type | 6 | nothing, not even MEMORY_VECT.type | 47 |
| MSP2_INAV_MISC.vbatScale Scale | nothing, not even track.eSlope | 0 | BATTERY_INFO.nominal_voltage V | 53 |
| MSP_SET_NAV_POSHOLD.userControlMode Enum | nothing, not even event.access | 0 | HIL_CONTROLS.nav_mode | 52 |
| MSP_SET_NAV_POSHOLD.maxManualClimbRate cm/s | nothing, not even spin.roll | 0 | HIGH_LATENCY.climb_rate m/s | 52 |
| MSP_VOLTAGE_METER_CONFIG.vbatWarningCell 0.1V | nothing, not even image.analysis | 0 | BATTERY_STATUS.voltages_ext mV | 52 |
| MSP_SDCARD_SUMMARY.sdCardState  | nothing, not even image.analysis | 0 | ONBOARD_COMPUTER_STATUS.storage_type | 52 |
| MSP_OSD_CONFIG.rssiAlarm % | nothing, not even contact.freq | 0 | GSM_LINK_STATUS.rssi | 52 |
| MSP_MISC.vbatScale Scale / 10 | nothing, not even track.eSlope | 0 | BATTERY_INFO.nominal_voltage V | 52 |
| MSP_MISC.vbatWarningCell 0.1V | nothing, not even image.analysis | 0 | BATTERY_STATUS.voltages_ext mV | 52 |
| MSP2_INAV_TEMP_SENSOR_CONFIG.alarmMax 0.1°C | nothing, not even sensor.model | 0 | CAMERA_THERMAL_RANGE.max degC | 52 |
| MSP_SENSOR_STATUS.overallHealth Boolean | nothing, not even image.analysis | 2 | nothing, not even MOTION_PLATFORM_STATE.health | 50 |
| MSP2_SENSOR_RANGEFINDER.quality 0-255 | nothing, not even image.resolution | 2 | nothing, not even RANGING_BEACON.range_accuracy mm | 50 |
| MSP_OSD_CHAR_WRITE.charData  | nothing, not even image.size | 7 | nothing, not even LOG_REQUEST_DATA.count bytes | 45 |
| MSP2_SENSOR_OPTIC_FLOW.quality  | nothing, not even image.quality | 11 | nothing, not even OPTICAL_FLOW.quality | 40 |
| MSP_BOARD_INFO.boardIdentifier  | nothing, not even remarks.source | 2 | nothing, not even AUTOPILOT_VERSION.vendor_id | 49 |
| MSP2_COMMON_TZ.tzOffsetMinutes Minutes | nothing, not even vertex.lon | 2 | nothing, not even CAMERA_IMAGE_CAPTURED.time_utc us | 49 |
| MSP_SET_BOARD_ALIGNMENT.rollAlign deci-degrees | nothing, not even attitude.roll | 19 | nothing, not even AHRS3.roll rad | 32 |
| MSP2_ADSB_VEHICLE.tslc s | nothing, not even event.time | 10 | nothing, not even AIS_VESSEL.tslc s | 40 |
| MSP_BUILD_INFO.buildDate  | nothing, not even event.start | 4 | nothing, not even BATTERY_INFO.manufacture_date | 46 |
| MSP_OSD_CONFIG.capAlarm mAh/mWh | nothing, not even request.wilcoby | 0 | SMART_BATTERY_INFO.capacity_full mAh | 50 |
| MSP_SET_RC_TUNING.dynamicThrottlePID  | nothing, not even event.qos | 0 | EFI_STATUS.throttle_position % | 50 |
| MSP2_INAV_SET_RATE_PROFILE.dynamicThrottlePID  | nothing, not even spin.roll | 0 | EFI_STATUS.throttle_position % | 50 |
| MSP_FAILSAFE_CONFIG.failsafeThrottle PWM | nothing, not even event.qos | 0 | nothing, not even HIL_CONTROLS.throttle | 50 |
| MSP2_INAV_SET_MISC.failsafeThrottle PWM | nothing, not even event.stale | 0 | nothing, not even VFR_HUD.throttle % | 50 |
| MSP2_INAV_SET_GEOZONE.maxAltitude cm | nothing, not even vertex.hae | 6 | nothing, not even UTM_GLOBAL_POSITION.alt mm | 44 |
| MSP_SET_CALIBRATION_DATA.opflowScale Scale * 256 | nothing, not even event.opex | 2 | nothing, not even OPTICAL_FLOW_RAD.quality | 47 |
| MSP2_COMMON_SET_SETTING.settingIdentifier  | nothing, not even event.uid | 0 | nothing, not even PARAM_EXT_VALUE.param_id | 49 |
| MSP2_INAV_MIXER.maxServos  | nothing, not even sensor.range | 0 | nothing, not even ASLUAV_STATUS.Servo_status | 49 |
| MSP_SIMULATOR.extFlags  | nothing, not even image.reason | 0 | nothing, not even CURRENT_EVENT_SEQUENCE.flags | 49 |
| MSP_RTH_AND_LAND_CONFIG.landMinAltVspd cm/s | nothing, not even spin.roll | 6 | nothing, not even GLOBAL_POSITION_INT.vz cm/s | 43 |
| MSP_SET_FILTER_CONFIG.accNotchCutoff Hz | nothing, not even sensor.roll | 0 | nothing, not even VIBRATION.clipping_0 | 49 |
| MSP2_COMMON_PG_LIST.endIndex  | nothing, not even event.uid | 0 | nothing, not even PARAM_EXT_VALUE.param_index | 49 |
| MSP2_INAV_TEMP_SENSOR_CONFIG.osdSymbol  | nothing, not even sensor.model | 6 | nothing, not even HIL_SENSOR.id | 43 |
| MSP_DATAFLASH_READ.address  | nothing, not even link.url | 2 | nothing, not even MEMORY_VECT.value | 47 |
| MSP_SET_FAILSAFE_CONFIG.failsafeFWPitchAngle deci-degrees | nothing, not even attitude.pitch | 7 | nothing, not even GIMBAL_MANAGER_SET_MANUAL_CONTROL.pitch | 42 |
| MSP2_INAV_OSD_ALARMS.negAltAlarm meters | nothing, not even vertex.hae | 6 | nothing, not even NAV_CONTROLLER_OUTPUT.alt_error m | 42 |
| MSP2_INAV_TEMP_SENSOR_CONFIG.alarmMin 0.1°C | nothing, not even sensor.model | 2 | nothing, not even CAMERA_THERMAL_RANGE.min degC | 46 |
| MSP2_INAV_LED_STRIP_CONFIG_EX.ledConfig  | nothing, not even event.how | 1 | nothing, not even LED_STRIP_CONFIG.mode | 47 |
| MSP_DATAFLASH_SUMMARY.totalSize  | nothing, not even image.size | 15 | nothing, not even ONBOARD_COMPUTER_STATUS.storage_total MiB | 32 |
| MSP_SET_OSD_CONFIG.itemIndex Index | nothing, not even event.uid | 4 | nothing, not even OSD_PARAM_CONFIG.osd_index | 43 |
| MSP_FEATURE.featureMask Bitmask | nothing, not even image.analysis | 6 | nothing, not even HIL_ACTUATOR_CONTROLS.flags | 41 |
| MSP_SET_PASSTHROUGH.status  | nothing, not even image.bands | 0 | nothing, not even ESC_INFO.error_count | 47 |
| MSP_DEBUGMSG.Message Text  | nothing, not even remarks.source | 0 | nothing, not even STATUSTEXT.text | 47 |
| MSP2_INAV_FWUPDT_STORE.firmwareChunk  | nothing, not even image.reason | 0 | nothing, not even AUTOPILOT_VERSION.flight_sw_version | 47 |
| MSP_IDENT.MultiWii version n/a | nothing, not even image.size | 2 | nothing, not even UAVCAN_NODE_INFO.sw_version_minor | 45 |
| MSP_IDENT.MSP Version n/a | nothing, not even image.size | 2 | nothing, not even UAVCAN_NODE_INFO.sw_version_minor | 45 |
| MSP_SET_RSSI_CONFIG.rssiChannel  | nothing, not even contact.modulation | 6 | nothing, not even MLRS_RADIO_LINK_STATS.rx_rssi2 | 40 |
| MSP2_ADSB_VEHICLE.ttl s | nothing, not even event.stale | 13 | nothing, not even ADSB_VEHICLE.tslc s | 32 |
| MSP2_SENSOR_HEADTRACKER.version  | nothing, not even remarks.keywords | 2 | nothing, not even UAVIONIX_ADSB_GET.ReqMessageId | 43 |
| MSP2_INAV_GEOZONE_VERTEX.vertexId  | nothing, not even polyline.closed | 2 | nothing, not even RALLY_POINT.idx | 43 |
| MSP2_INAV_SET_MISC.vbatWarningCell 0.01V | nothing, not even request.wilcoby | 0 | nothing, not even BATTERY_STATUS.voltages mV | 45 |
| MSP2_INAV_SET_BATTERY_CONFIG.vbatWarningCell 0.01V | nothing, not even request.wilcoby | 0 | nothing, not even BATTERY_STATUS.voltages mV | 45 |
| MSP_SENSOR_STATUS.rangefinderStatus Enum | nothing, not even sensor.type | 4 | nothing, not even RANGING_BEACON.status | 40 |
| MSP2_COMMON_SETTING.settingValue  | nothing, not even image.size | 4 | nothing, not even LED_CONTROL.custom_len | 40 |
| MSP_SET_NAME.craftName  | nothing, not even contact.hostname | 2 | nothing, not even BATTLE_DAMAGE_ASSESSMENT.target_name | 42 |
| MSP2_INAV_ANALOG.mWhDrawn mWh | nothing, not even image.size | 0 | nothing, not even EFI_STATUS.fuel_consumed cm^3 | 44 |
| MSP2_INAV_FW_APPROACH.landAlt cm | nothing, not even vertex.hae | 4 | nothing, not even OPEN_DRONE_ID_LOCATION.height m | 40 |
| MSP_SET_BOARD_ALIGNMENT.yawAlign deci-degrees | nothing, not even attitude.yaw | 11 | nothing, not even POSITION_TARGET_LOCAL_NED.yaw rad | 32 |
| MSP_FILTER_CONFIG.yawLpfHz Hz | nothing, not even attitude.yaw | 11 | nothing, not even ATTITUDE.yaw rad | 32 |
| MSP2_INAV_MISC2.autoThrottleFlag Boolean | nothing, not even spin.roll | 2 | nothing, not even EFI_STATUS.throttle_position % | 41 |
| MSP_RX_CONFIG.serialRxProvider Enum | nothing, not even sensor.type | 6 | nothing, not even SERIAL_CONTROL.device | 37 |
| MSP_STATUS_EX.profile Index | nothing, not even dxf.level | 0 | nothing, not even STORM32_GIMBAL_MANAGER_STATUS.profile | 43 |
| MSP_SET_MISC.failsafeThrottle PWM | nothing, not even event.stale | 0 | nothing, not even VFR_HUD.throttle % | 43 |
| MSP2_INAV_OSD_ALARMS.baroTempMaxAlarm degrees C | nothing, not even vertex.hae | 0 | nothing, not even CAMERA_THERMAL_RANGE.max degC | 43 |
| MSP_SET_SENSOR_CONFIG.magHardware  | nothing, not even sensor.north | 2 | nothing, not even MAG_CAL_PROGRESS.compass_id | 41 |
| MSP_STATUS_EX.armingFlags Bitmask | nothing, not even image.reason | 1 | nothing, not even HEARTBEAT.custom_mode | 42 |
| MSP_STATUS_EX.accCalibAxisFlags Bitmask | nothing, not even sensor.roll | 7 | nothing, not even SENSOR_OFFSETS.accel_cal_x | 36 |
| MSP_SET_RC_TUNING.rollRate  | nothing, not even sensor.roll | 2 | nothing, not even MANUAL_SETPOINT.roll rad/s | 40 |
| MSP2_INAV_SET_RATE_PROFILE.stabRollRate  | nothing, not even sensor.roll | 2 | nothing, not even MANUAL_SETPOINT.roll rad/s | 40 |
| MSP2_INAV_MISC.midRc PWM | nothing, not even sensor.range | 1 | nothing, not even RADIO_RC_CHANNELS.channels | 41 |
| MSP_FAILSAFE_CONFIG.failsafeRecoveryDelay 0.1s | nothing, not even contact.hostname | 0 | nothing, not even LIMITS_STATUS.last_recovery ms | 42 |
| MSP_SET_CALIBRATION_DATA.magZeroZ Raw ADC | nothing, not even sensor.azimuth | 3 | nothing, not even SET_MAG_OFFSETS.mag_ofs_z | 39 |
| MSP_POSITION_ESTIMATION_CONFIG.weightXYGPSV Weight * 100 | nothing, not even point.lat | 3 | nothing, not even AIRSPEED_AUTOCAL.vy m/s | 39 |
| MSP_ACTIVEBOXES.activeModes Bitmask | nothing, not even image.analysis | 2 | nothing, not even HIL_ACTUATOR_CONTROLS.flags | 40 |
| MSP2_INAV_DRONECAN_ASYNC_REQUEST.seq  | nothing, not even request.authority | 2 | nothing, not even SECURE_COMMAND_REPLY.sequence | 40 |
| MSP_DATAFLASH_SUMMARY.usedSize  | nothing, not even image.size | 17 | nothing, not even ONBOARD_COMPUTER_STATUS.storage_usage MiB | 24 |
| MSP_SDCARD_SUMMARY.freeSpaceKB  | nothing, not even image.size | 10 | nothing, not even STORAGE_INFORMATION.available_capacity MiB | 31 |
| MSP2_INAV_MISC.cellCount Count | nothing, not even image.bands | 2 | nothing, not even BATTERY_STATUS.voltages_ext mV | 39 |
| MSP_DATAFLASH_READ.address  | nothing, not even image.url | 0 | nothing, not even MEMORY_VECT.value | 41 |
| MSP_MISC.midRc PWM | nothing, not even sensor.range | 0 | nothing, not even RC_CHANNELS_OVERRIDE_V2.channels | 41 |
| MSP_SET_RC_TUNING.throttleExpo  | nothing, not even event.opex | 0 | nothing, not even VFR_HUD.throttle % | 41 |
| MSP2_INAV_ANALOG.powerDraw 0.01W | nothing, not even image.size | 0 | nothing, not even GENERATOR_STATUS.power_generated W | 41 |
| MSP2_INAV_SET_RATE_PROFILE.throttleExpo  | nothing, not even event.opex | 0 | nothing, not even VFR_HUD.throttle % | 41 |
| MSP2_INAV_OSD_ALARMS.baroTempMinAlarm degrees C | nothing, not even vertex.hae | 0 | nothing, not even SENSOR_OFFSETS.raw_temp | 41 |
| MSP2_INAV_OSD_ALARMS.adsbAlertDistance meters | nothing, not even contact.dsn | 0 | nothing, not even ADSB_VEHICLE.altitude_type | 41 |
| MSP2_INAV_LOGIC_CONDITIONS.operandBType  | nothing, not even event.type | 9 | nothing, not even OPEN_DRONE_ID_OPERATOR_ID.operator_id_type | 32 |
| MSP_CALIBRATION_DATA.accCalibAxisFlags Bitmask | nothing, not even sensor.roll | 7 | nothing, not even MAG_CAL_PROGRESS.cal_mask | 34 |
| MSP2_INAV_SET_LOGIC_CONDITIONS.operandAType  | nothing, not even event.type | 8 | nothing, not even OPEN_DRONE_ID_OPERATOR_ID.operator_id_type | 32 |
| MSP2_INAV_LOGIC_CONDITIONS_SINGLE.operandAType  | nothing, not even event.type | 8 | nothing, not even OPEN_DRONE_ID_OPERATOR_ID.operator_id_type | 32 |
| MSP_SET_SENSOR_ALIGNMENT.opflowAlign  | nothing, not even event.opex | 6 | nothing, not even OPTICAL_FLOW_RAD.quality | 34 |
| MSP_FW_CONFIG.maxBankAngle degrees | nothing, not even image.fov | 6 | nothing, not even GIMBAL_DEVICE_INFORMATION.yaw_max rad | 34 |
| MSP_SET_ADVANCED_CONFIG.servoPwmRate Hz | nothing, not even spin.yaw | 0 | nothing, not even SERVO_OUTPUT_RAW.servo10_raw us | 40 |
| MSP_SENSOR_STATUS.gpsStatus Enum | nothing, not even image.georegistered | 0 | nothing, not even GNSS_INTEGRITY.authentication_state | 40 |
| MSP_GPSSTATISTICS.hwVersion  | nothing, not even vertex.lat | 0 | nothing, not even HIGH_LATENCY.gps_fix_type | 40 |
| MSP_SET_WP.flag Bitmask | nothing, not even polyline.closed | 0 | nothing, not even HIL_ACTUATOR_CONTROLS.flags | 40 |
| MSP_SELECT_SETTING.profileIndex  | nothing, not even request.to | 0 | nothing, not even STORM32_GIMBAL_MANAGER_STATUS.profile | 40 |
| MSP2_COMMON_SETTING_INFO.profileIndex  | nothing, not even request.to | 0 | nothing, not even STORM32_GIMBAL_MANAGER_STATUS.profile | 40 |
| MSP2_INAV_SET_MISC.vbatCellDetect 0.01V | nothing, not even image.analysis | 0 | nothing, not even BATTERY_STATUS.voltages mV | 40 |
| MSP2_INAV_SET_BATTERY_CONFIG.vbatCellDetect 0.01V | nothing, not even image.analysis | 0 | nothing, not even BATTERY_STATUS.voltages mV | 40 |
| MSP2_INAV_DRONECAN_NODES.nodeCount  | nothing, not even image.bands | 0 | nothing, not even SENSORPOD_STATUS.recording_nodes_count | 40 |
| MSP2_ADSB_VEHICLE_LIST.maxVehicles  | nothing, not even image.bands | 0 | nothing, not even UAVIONIX_ADSB_OUT_CFG.emitterType | 40 |
| MSP2_ADSB_VEHICLE_LIST.totalVehicleMsgs  | nothing, not even remarks.keywords | 0 | nothing, not even UAVIONIX_ADSB_OUT_CFG.emitterType | 40 |
| MSP_RTH_AND_LAND_CONFIG.rthAltControlMode Enum | nothing, not even point.hae | 0 | nothing, not even RANGING_BEACON.alt_type | 39 |
| MSP_OSD_CONFIG.altAlarm meters | nothing, not even vertex.hae | 6 | nothing, not even GLOBAL_POSITION_SENSOR.alt m | 33 |
| MSP_SENSOR_STATUS.magStatus Enum | nothing, not even sensor.north | 6 | nothing, not even MAG_CAL_PROGRESS.compass_id | 33 |
| MSP2_SENSOR_GPS.hdop HDOP * 100 | nothing, not even track.eSlope | 6 | nothing, not even UTM_GLOBAL_POSITION.h_acc mm | 33 |
| MSP2_INAV_PROGRAMMING_PID.gainD  | nothing, not even track.eSlope | 0 | nothing, not even ADAP_TUNING.sigma_dot | 39 |
| MSP2_INAV_SET_PROGRAMMING_PID.gainD  | nothing, not even track.eSlope | 0 | nothing, not even ADAP_TUNING.sigma_dot | 39 |
| MSP2_INAV_SET_FW_APPROACH.landHeading1 degrees | nothing, not even ellipse.angle | 0 | nothing, not even HIGH_LATENCY.heading_sp cdeg | 39 |
| MSP_FW_CONFIG.pitchToThrottle us/deg | nothing, not even spin.roll | 11 | nothing, not even VFR_HUD.throttle % | 27 |
| MSP2_INAV_SET_LOGIC_CONDITIONS.operandBType  | nothing, not even event.type | 7 | nothing, not even OPEN_DRONE_ID_OPERATOR_ID.operator_id_type | 32 |
| MSP2_INAV_LOGIC_CONDITIONS_SINGLE.operandBType  | nothing, not even event.type | 7 | nothing, not even OPEN_DRONE_ID_OPERATOR_ID.operator_id_type | 32 |
| MSP2_INAV_ESC_SRXL2_STATUS.lastResult  | nothing, not even event.time | 2 | nothing, not even MAG_CAL_PROGRESS.cal_status | 37 |
| MSP_SIMULATOR.debugFlags  | nothing, not even image.reason | 2 | nothing, not even GLOBAL_POSITION_SENSOR.flags | 36 |
| MSP_VTXTABLE_POWERLEVEL.labelLength  | nothing, not even image.height | 1 | nothing, not even DATA32.len bytes | 37 |
| MSP2_COMMON_SERIAL_CONFIG.telemetryBaudIndex  | nothing, not even contact.freq | 2 | nothing, not even MLRS_RADIO_LINK_INFORMATION.rx_frame_rate Hz | 36 |
| MSP_SIMULATOR.imuPitch  | nothing, not even attitude.pitch | 11 | nothing, not even ASLCTRL_DATA.PitchAngleRef deg | 26 |
| MSP_RTH_AND_LAND_CONFIG.emergDescentRate cm/s | nothing, not even track.slope | 6 | nothing, not even TARGET_COORD.vz m/s | 31 |
| MSP_SERVO_CONFIGURATIONS.max PWM | nothing, not even sensor.range | 0 | nothing, not even SERVO_OUTPUT_RAW.servo5_raw us | 37 |
| MSP2_INAV_SERVO_CONFIG.max PWM | nothing, not even sensor.range | 0 | nothing, not even SERVO_OUTPUT_RAW.servo5_raw us | 37 |
| MSP_FILTER_CONFIG.accNotchCutoff Hz | nothing, not even sensor.roll | 0 | nothing, not even VIBRATION.clipping_0 | 37 |
| MSP_SET_RC_TUNING.throttleMid  | nothing, not even event.qos | 0 | nothing, not even HIL_CONTROLS.throttle | 37 |
| MSP2_COMMON_SETTING.settingIdentifier  | nothing, not even event.uid | 0 | nothing, not even PARAM_EXT_VALUE.param_id | 37 |
| MSP2_INAV_MISC.capacityWarning mAh/mWh | nothing, not even remarks.time | 0 | nothing, not even BATTERY_INFO.full_charge_capacity Ah | 37 |
| MSP2_INAV_BATTERY_CONFIG.capacityWarning mAh/mWh | nothing, not even remarks.time | 0 | nothing, not even BATTERY_INFO.full_charge_capacity Ah | 37 |
| MSP2_INAV_SET_RATE_PROFILE.throttleMid  | nothing, not even event.qos | 0 | nothing, not even HIL_CONTROLS.throttle | 37 |
| MSP2_INAV_SET_FW_APPROACH.approachAlt cm | nothing, not even vertex.hae | 0 | nothing, not even UTM_GLOBAL_POSITION.next_alt mm | 37 |
| MSP_ADVANCED_CONFIG.servoPwmRate Hz | nothing, not even spin.yaw | 2 | nothing, not even SERVO_OUTPUT_RAW.servo5_raw us | 35 |
| MSP_SET_SERVO_CONFIGURATION.max PWM | nothing, not even request.notify | 2 | nothing, not even SERVO_OUTPUT_RAW.servo5_raw us | 35 |
| MSP_SET_VTX_CONFIG.bandChanOrFreq  | nothing, not even contact.modulation | 11 | nothing, not even MLRS_RADIO_LINK_INFORMATION.band_str | 25 |
| MSP_SENSOR_STATUS.baroStatus Enum | nothing, not even sensor.elevation | 4 | nothing, not even HYGROMETER_SENSOR.id | 32 |
| MSP_NAME.craftName  | nothing, not even contact.hostname | 2 | nothing, not even BATTLE_DAMAGE_ASSESSMENT.target_name | 34 |
| MSP2_ADSB_VEHICLE.heading 1e-2 deg | nothing, not even attitude.yaw | 2 | nothing, not even GLOBAL_POSITION_INT.hdg cdeg | 34 |
| MSP_SET_CALIBRATION_DATA.magGainX Raw ADC | nothing, not even sensor.north | 0 | nothing, not even MAG_CAL_PROGRESS.compass_id | 36 |
| MSP_STATUS.profile Index | nothing, not even image.bands | 0 | nothing, not even STORM32_GIMBAL_MANAGER_STATUS.profile | 36 |
| MSP2_INAV_MISC.capacityCritical mAh/mWh | nothing, not even link.type | 0 | nothing, not even SMART_BATTERY_INFO.capacity_full mAh | 36 |
| MSP2_INAV_BATTERY_CONFIG.capacityCritical mAh/mWh | nothing, not even link.type | 0 | nothing, not even SMART_BATTERY_INFO.capacity_full mAh | 36 |
| MSP2_INAV_GEOZONE_VERTEX.geozoneIndex  | nothing, not even vertex.lon | 9 | nothing, not even AHRS2.lng degE7 | 27 |
| MSP2_INAV_BATTERY_CONFIG.currentScale 0.1 mV/A | nothing, not even image.resolution | 0 | nothing, not even SENS_POWER.adc121_cspb_amp A | 36 |
| MSP2_COMMON_SET_SERIAL_CONFIG.telemetryBaudIndex  | nothing, not even contact.modulation | 2 | nothing, not even LINK_NODE_STATUS.tx_rate bytes/s | 34 |
| MSP2_SET_BLACKBOX_CONFIG.blackboxIncludeFlags  | nothing, not even image.analysis | 2 | nothing, not even RALLY_POINT.flags | 34 |
| MSP2_INAV_CUSTOM_OSD_ELEMENT.elementIndex  | nothing, not even contact.phone | 4 | nothing, not even PARAM_EXT_VALUE.param_index | 31 |
| MSP2_INAV_SET_CUSTOM_OSD_ELEMENTS.elementIndex  | nothing, not even contact.phone | 4 | nothing, not even PARAM_EXT_VALUE.param_index | 31 |
| MSP_SENSOR_CONFIG.baroHardware  | nothing, not even sensor.type | 9 | nothing, not even SENSOR_OFFSETS.raw_press | 26 |
| MSP_RTH_AND_LAND_CONFIG.landSlowdownMaxAlt cm | nothing, not even vertex.hae | 4 | nothing, not even EKF_STATUS_REPORT.terrain_alt_variance | 31 |
| MSP_SET_CALIBRATION_DATA.magGainY Raw ADC | nothing, not even attitude.yaw | 0 | nothing, not even MAG_CAL_PROGRESS.compass_id | 35 |
| MSP2_COMMON_SET_MOTOR_MIXER.motorIndex Index | nothing, not even track.slope | 0 | nothing, not even ESC_INFO.index | 35 |
| MSP2_INAV_LOGIC_CONDITIONS_CONFIGURED.configuredMaskLow Bitmask | nothing, not even image.quality | 0 | nothing, not even CURRENT_EVENT_SEQUENCE.flags | 35 |
| MSP2_INAV_CUSTOM_OSD_ELEMENT.partType  | nothing, not even image.type | 11 | nothing, not even TARGET_RELATIVE.type | 23 |
| MSP2_INAV_SET_CUSTOM_OSD_ELEMENTS.partType  | nothing, not even image.type | 11 | nothing, not even TARGET_RELATIVE.type | 23 |
| MSP_WP_GETINFO.wpCapabilities  | nothing, not even event.access | 2 | nothing, not even COMPONENT_INFORMATION_BASIC.capabilities | 32 |
| MSP_OSD_CONFIG.negAltAlarm meters | nothing, not even vertex.hae | 2 | nothing, not even NAV_CONTROLLER_OUTPUT.alt_error m | 32 |
| MSP_SET_ADVANCED_CONFIG.motorPwmRate Hz | nothing, not even track.speed | 2 | nothing, not even ASLUAV_STATUS.Motor_rpm | 32 |
| MSP_SERVO_CONFIGURATIONS.middle PWM | nothing, not even track.slope | 0 | nothing, not even SERVO_OUTPUT_RAW.servo3_raw us | 34 |
| MSP2_INAV_SERVO_CONFIG.middle PWM | nothing, not even track.slope | 0 | nothing, not even SERVO_OUTPUT_RAW.servo3_raw us | 34 |
| MSP2_INAV_TIMER_OUTPUT_MODE.outputMode  | nothing, not even image.type | 2 | nothing, not even ACTUATOR_OUTPUT_STATUS.active | 32 |
| MSP_ANALOG.amperage 0.01A | nothing, not even image.size | 0 | nothing, not even BATTERY_INFO.discharge_maximum_current A | 34 |
| MSP_SET_RC_TUNING.tpaBreakpoint  | nothing, not even event.qos | 0 | nothing, not even VFR_HUD.throttle % | 34 |
| MSP2_INAV_SET_RATE_PROFILE.tpaBreakpoint  | nothing, not even event.qos | 0 | nothing, not even VFR_HUD.throttle % | 34 |
| MSP2_INAV_EZ_TUNE.rate  | nothing, not even spin.yaw | 0 | nothing, not even ADAP_TUNING.desired deg/s | 34 |
| MSP_SET_MODE_RANGE.modePermanentId ID | nothing, not even link.uid | 2 | nothing, not even MANUAL_SETPOINT.mode_switch | 32 |
| MSP2_INAV_STATUS.cpuLoad % | nothing, not even image.size | 2 | nothing, not even ONBOARD_COMPUTER_STATUS.cpu_combined | 32 |
| MSP_SET_SENSOR_CONFIG.opflowHardware  | nothing, not even event.opex | 7 | nothing, not even OPTICAL_FLOW_RAD.quality | 27 |
| MSP_RX_CONFIG.rxMinUsec PWM | nothing, not even image.width | 3 | nothing, not even LOWEHEISER_GOV_EFI.efi_pw ms | 31 |
| MSP_SET_SERVO_CONFIGURATION.min PWM | nothing, not even request.notify | 2 | nothing, not even SERVO_OUTPUT_RAW.servo1_raw us | 32 |
| MSP_RX_CONFIG.rxMaxUsec PWM | nothing, not even image.width | 2 | nothing, not even MLRS_RADIO_LINK_INFORMATION.rx_ser_data_rate | 31 |
| MSP2_COMMON_SERIAL_CONFIG.peripheralBaudIndex  | nothing, not even contact.freq | 2 | nothing, not even MLRS_RADIO_LINK_INFORMATION.rx_frame_rate Hz | 31 |
| MSP2_INAV_EZ_TUNE.enabled  | nothing, not even image.analysis | 2 | nothing, not even PLAY_TUNE.tune2 | 31 |
| MSP_SET_CALIBRATION_DATA.magGainZ Raw ADC | nothing, not even sensor.north | 0 | nothing, not even MAG_CAL_PROGRESS.compass_id | 33 |
| MSP_BOXIDS.boxIds  | nothing, not even event.uid | 0 | nothing, not even DEBUG_FLOAT_ARRAY.array_id | 33 |
| MSP_3D.neutral PWM | nothing, not even ellipse.angle | 0 | nothing, not even SET_ATTITUDE_TARGET.thrust_body | 33 |
| MSP_SET_MOTOR.motorValues PWM | nothing, not even track.slope | 0 | nothing, not even ACTUATOR_OUTPUT_STATUS.actuator | 33 |
| MSP2_INAV_SET_MISC.cellCount Count | nothing, not even image.bands | 0 | nothing, not even BATTERY_STATUS.voltages mV | 33 |
| MSP2_INAV_SET_BATTERY_CONFIG.cellCount Count | nothing, not even image.bands | 0 | nothing, not even BATTERY_STATUS.voltages mV | 33 |
| MSP2_INAV_EZ_TUNE_SET.enabled  | nothing, not even image.georegistered | 0 | nothing, not even SET_MODE.target_system | 33 |
| MSP_POSITION_ESTIMATION_CONFIG.weightXYGPSP Weight * 100 | nothing, not even point.lat | 9 | nothing, not even GPS2_RAW.eph | 24 |
| MSP2_INAV_FW_APPROACH.approachAlt cm | nothing, not even attitude.pitch | 2 | nothing, not even UTM_GLOBAL_POSITION.next_alt mm | 31 |
| MSP_POSITION_ESTIMATION_CONFIG.weightZBaroP Weight * 100 | nothing, not even point.lat | 1 | nothing, not even OPEN_DRONE_ID_LOCATION.barometer_accuracy | 32 |
| MSP_SIMULATOR.osdRows  | nothing, not even image.bands | 7 | nothing, not even OSD_PARAM_CONFIG.osd_index | 26 |
| MSP2_ADSB_VEHICLE.horVelocity cm/s | nothing, not even track.speed | 7 | nothing, not even ADSB_VEHICLE.hor_velocity cm/s | 26 |
| MSP_SET_ADVANCED_CONFIG.gyroSyncDenom  | nothing, not even event.access | 2 | nothing, not even SET_MODE.custom_mode | 31 |
| MSP_SET_ADVANCED_CONFIG.pidProcessDenom  | nothing, not even event.access | 2 | nothing, not even SET_MODE.custom_mode | 31 |
| MSP_SET_ADVANCED_CONFIG.useUnsyncedPwm  | nothing, not even event.access | 2 | nothing, not even SET_MODE.custom_mode | 31 |
| MSP_SET_ADVANCED_CONFIG.legacyGyroSync  | nothing, not even event.access | 2 | nothing, not even SET_MODE.custom_mode | 31 |
| MSP2_COMMON_TZ.tzAutoDst Boolean | nothing, not even remarks.time | 2 | nothing, not even SENSORPOD_STATUS.timestamp ms | 31 |
| MSP2_COMMON_SET_SERIAL_CONFIG.peripheralBaudIndex  | nothing, not even contact.freq | 2 | nothing, not even LINK_NODE_STATUS.tx_rate bytes/s | 31 |
| MSP2_INAV_FW_APPROACH.landHeading2 degrees | nothing, not even ellipse.angle | 2 | nothing, not even NAV_CONTROLLER_OUTPUT.nav_bearing deg | 31 |
| MSP2_INAV_DRONECAN_NODES.mode  | nothing, not even request.notify | 4 | nothing, not even UAVCAN_NODE_STATUS.health | 28 |
| MSP_API_VERSION.apiVersionMinor  | nothing, not even image.analysis | 0 | nothing, not even UAVCAN_NODE_INFO.sw_version_minor | 32 |
| MSP_INAV_PID.legacyGyroLpf Hz | nothing, not even spin.yaw | 0 | nothing, not even SENSOR_OFFSETS.gyro_cal_y | 32 |
| MSP_SET_ADJUSTMENT_RANGE.adjustmentFunction  | nothing, not even event.opex | 0 | nothing, not even PARAM_EXT_SET.param_value | 32 |
| MSP_OSD_CONFIG.itemPositions packed | nothing, not even event.opex | 0 | nothing, not even OSD_PARAM_CONFIG.osd_screen | 32 |
| MSP_SET_FILTER_CONFIG.gyroMainLpfHz Hz | nothing, not even ellipse.major | 0 | nothing, not even SENSOR_OFFSETS.gyro_cal_y | 32 |
| MSP_SENSOR_STATUS.gyroStatus Enum | nothing, not even sensor.roll | 6 | nothing, not even SENSOR_OFFSETS.gyro_cal_y | 26 |
| MSP2_COMMON_SET_SERIAL_CONFIG.mspBaudIndex  | nothing, not even contact.modulation | 0 | nothing, not even DATA_STREAM.message_rate Hz | 32 |
| MSP2_SENSOR_HEADTRACKER.sensitivity  | nothing, not even sensor.elevation | 7 | nothing, not even STORM32_GIMBAL_MANAGER_INFORMATION.yaw_max rad | 25 |
| MSP2_INAV_BATTERY_CONFIG.currentOffset mV | nothing, not even sensor.azimuth | 0 | nothing, not even BATTERY2.current_battery cA | 32 |
| MSP2_INAV_RATE_PROFILE.dynamicThrottlePID  | nothing, not even link.type | 0 | nothing, not even EFI_STATUS.throttle_position % | 32 |
| MSP2_INAV_MC_BRAKING.brakingBoostSpeedThreshold cm/s | nothing, not even track.speed | 6 | nothing, not even VFR_HUD.throttle % | 26 |
| MSP2_INAV_OSD_LAYOUTS.itemCount  | nothing, not even image.bands | 6 | nothing, not even OSD_PARAM_CONFIG.osd_index | 26 |
| MSP2_INAV_SET_FW_APPROACH.landHeading2 degrees | nothing, not even image.url | 0 | nothing, not even RALLY_POINT.land_dir cdeg | 32 |
| MSP2_INAV_ESC_SRXL2_STATUS.phase  | nothing, not even ellipse.major | 0 | nothing, not even MAG_CAL_PROGRESS.cal_status | 32 |
| MSP2_COMMON_SET_MSP_RC_LINK_STATS.sublinkID  | nothing, not even link.uid | 16 | nothing, not even RESOURCE_REQUEST.uri | 16 |
| MSP2_COMMON_SET_MSP_RC_INFO.sublinkID  | nothing, not even link.uid | 16 | nothing, not even RESOURCE_REQUEST.uri | 16 |
| MSP2_INAV_OSD_LAYOUTS.layoutCount  | nothing, not even image.bands | 6 | nothing, not even OSD_PARAM_CONFIG.osd_screen | 26 |
| MSP2_INAV_OSD_SET_ALARMS.imuTempMaxAlarm degrees C | nothing, not even event.uid | 0 | nothing, not even RAW_IMU.temperature cdegC | 32 |
| MSP_SET_VOLTAGE_METER_CONFIG.vbatScale Scale / 10 | nothing, not even track.eSlope | 0 | nothing, not even BATTERY_STATUS.voltages mV | 31 |
| MSP_SET_MISC.vbatScale Scale / 10 | nothing, not even track.eSlope | 0 | nothing, not even BATTERY_STATUS.voltages mV | 31 |
| MSP2_INAV_STATUS.profileAndBattProfile Packed | nothing, not even image.bands | 0 | nothing, not even SENS_BATMON.operationstatus | 31 |
| MSP2_INAV_OSD_LAYOUTS.layoutIndex  | nothing, not even dxf.level | 0 | nothing, not even OSD_PARAM_CONFIG.osd_index | 31 |
| MSP2_INAV_LOGIC_CONDITIONS_CONFIGURED.configuredMaskHigh Bitmask | nothing, not even image.reason | 0 | nothing, not even HIL_ACTUATOR_CONTROLS.flags | 31 |
| MSP2_ADSB_LIMITS.distanceWarning m | nothing, not even contact.freq | 0 | nothing, not even UAVIONIX_ADSB_OUT_CFG.emitterType | 31 |
| MSP_SET_NAV_POSHOLD.mcAltHoldThrottleType Enum | nothing, not even track.speed | 0 | nothing, not even COMPASSMOT_STATUS.throttle d% | 31 |
| MSP_SET_FW_CONFIG.maxBankAngle degrees | nothing, not even image.fov | 7 | nothing, not even GIMBAL_DEVICE_INFORMATION.yaw_max rad | 24 |
| MSP_LED_COLORS.saturation  | nothing, not even image.bands | 7 | nothing, not even LED_STRIP_CONFIG.colors | 24 |
| MSP_SET_LED_COLORS.saturation  | nothing, not even image.bands | 7 | nothing, not even LED_STRIP_CONFIG.colors | 24 |
| MSP2_INAV_FW_APPROACH.approachDirection Enum | nothing, not even track.course | 7 | nothing, not even HIGH_LATENCY2.wind_heading deg/2 | 24 |
| MSP_SDCARD_SUMMARY.sdCardSupported Bitmask | nothing, not even image.analysis | 6 | nothing, not even AIS_VESSEL.flags | 24 |
| MSP_SET_FILTER_CONFIG.yawLpfHz Hz | nothing, not even attitude.yaw | 7 | nothing, not even ATTITUDE.yaw rad | 23 |
| MSP_VTXTABLE_POWERLEVEL.powerLevelIndex  | nothing, not even dxf.level | 6 | nothing, not even PARAM_EXT_VALUE.param_index | 24 |
| MSP_SIMULATOR.osdCols  | nothing, not even image.bands | 6 | nothing, not even OSD_PARAM_CONFIG.osd_index | 24 |
| MSP2_INAV_EZ_TUNE.response  | nothing, not even event.qos | 0 | nothing, not even AIRLINK_AUTH_RESPONSE.resp_type | 30 |
| MSP2_INAV_GEOZONE.maxAltitude cm | nothing, not even vertex.hae | 6 | nothing, not even UAVIONIX_ADSB_OUT_DYNAMIC.gpsAlt mm | 24 |
| MSP_SET_FAILSAFE_CONFIG.failsafeProcedure Enum | nothing, not even link.type | 0 | nothing, not even HIGH_LATENCY.failsafe | 30 |
| MSP_SET_BOARD_ALIGNMENT.pitchAlign deci-degrees | nothing, not even attitude.pitch | 6 | nothing, not even REXROTH_MOTION_PLATFORM.platform_setpoint_pitch rad | 23 |
| MSP2_INAV_SET_MC_BRAKING.brakingSpeedThreshold cm/s | nothing, not even track.speed | 7 | nothing, not even VFR_HUD.throttle % | 23 |
| MSP_SET_FAILSAFE_CONFIG.failsafeOffDelay 0.1s | nothing, not even event.stale | 2 | nothing, not even HIGH_LATENCY.failsafe | 27 |
| MSP2_INAV_DRONECAN_NODES.nodeID  | nothing, not even link.uid | 2 | nothing, not even OPEN_DRONE_ID_LOCATION.id_or_mac | 27 |
| MSP_SET_POSITION_ESTIMATION_CONFIG.weightZGPSP Weight * 100 | nothing, not even point.lat | 6 | nothing, not even SENSOR_OFFSETS.gyro_cal_z | 23 |
| MSP_SET_POSITION_ESTIMATION_CONFIG.weightZGPSV Weight * 100 | nothing, not even point.lat | 6 | nothing, not even SENSOR_OFFSETS.gyro_cal_z | 23 |
| MSP2_COMMON_SET_RADAR_POS.speed cm/s | nothing, not even track.speed | 7 | nothing, not even VFR_HUD.groundspeed m/s | 22 |
| MSP2_SENSOR_HEADTRACKER.pan  | nothing, not even image.fov | 6 | nothing, not even STORM32_GIMBAL_MANAGER_INFORMATION.yaw_max rad | 23 |
| MSP2_SENSOR_HEADTRACKER.tilt  | nothing, not even image.fov | 6 | nothing, not even STORM32_GIMBAL_MANAGER_INFORMATION.yaw_max rad | 23 |
| MSP2_SENSOR_HEADTRACKER.roll  | nothing, not even image.fov | 6 | nothing, not even STORM32_GIMBAL_MANAGER_INFORMATION.yaw_max rad | 23 |
| MSP2_INAV_TEMP_SENSOR_CONFIG.label  | nothing, not even sensor.model | 7 | nothing, not even HIL_SENSOR.id | 22 |
| MSP2_INAV_LOGIC_CONDITIONS.operandAValue  | nothing, not even link.uid | 6 | nothing, not even PARAM_VALUE_ARRAY.param_index_first | 23 |
| MSP2_INAV_LOGIC_CONDITIONS_SINGLE.activatorId  | nothing, not even link.uid | 6 | nothing, not even FIRES.effector_id | 23 |
| MSP2_COMMON_SETTING_INFO.profileCount  | nothing, not even image.bands | 3 | nothing, not even STORM32_GIMBAL_MANAGER_STATUS.profile | 26 |
| MSP_BOARD_INFO.targetName  | nothing, not even link.relation | 2 | nothing, not even BATTLE_DAMAGE_ASSESSMENT.target_name | 27 |
| MSP_RTH_AND_LAND_CONFIG.rthAllowLanding Boolean | nothing, not even image.georegistered | 2 | nothing, not even AUTOPILOT_STATE_FOR_GIMBAL_DEVICE.landed_state | 27 |
| MSP_RTH_AND_LAND_CONFIG.landSlowdownMinAlt cm | nothing, not even vertex.hae | 2 | nothing, not even HIL_STATE_QUATERNION.vz cm/s | 27 |
| MSP2_INAV_DRONECAN_ASYNC_REQUEST.accepted  | nothing, not even request.authority | 2 | nothing, not even OPEN_DRONE_ID_LOCATION.id_or_mac | 27 |
| MSP_DATAFLASH_READ.data  | nothing, not even image.size | 6 | nothing, not even ESC_EEPROM.length | 22 |
| MSP_SET_FAILSAFE_CONFIG.failsafeMinDistance cm | nothing, not even point.ce | 6 | nothing, not even OBSTACLE_DISTANCE_3D.min_distance m | 22 |
| MSP2_INAV_LOGIC_CONDITIONS.operandAType  | nothing, not even event.type | 6 | nothing, not even OPEN_DRONE_ID_OPERATOR_ID.operator_id_type | 22 |
| MSP_SET_FAILSAFE_CONFIG.failsafeDelay 0.1s | nothing, not even event.stale | 2 | nothing, not even HIGH_LATENCY.failsafe | 26 |
| MSP_FAILSAFE_CONFIG.failsafeProcedure Enum | nothing, not even point.ce | 0 | nothing, not even HIGH_LATENCY.failsafe | 28 |
| MSP_SERVO_CONFIGURATIONS.min PWM | nothing, not even ellipse.minor | 0 | nothing, not even SERVO_OUTPUT_RAW.servo1_raw us | 28 |
| MSP2_COMMON_SET_MSP_RC_LINK_STATS.validLink Boolean | nothing, not even image.url | 16 | nothing, not even FW_SOARING_DATA.valid | 12 |
| MSP2_INAV_OSD_SET_ALARMS.imuTempMinAlarm degrees C | nothing, not even event.time | 0 | nothing, not even RAW_IMU.temperature cdegC | 28 |
| MSP2_INAV_SERVO_CONFIG.min PWM | nothing, not even ellipse.minor | 0 | nothing, not even SERVO_OUTPUT_RAW.servo1_raw us | 28 |
| MSP_IDENT.Mixer Mode Enum | nothing, not even event.type | 4 | nothing, not even VIDEO_STREAM_INFORMATION.type | 23 |
| MSP_SENSOR_CONFIG.rangefinderHardware  | nothing, not even sensor.type | 15 | nothing, not even RWS_STATE.weapon_type | 12 |
| MSP_SET_CALIBRATION_DATA.magZeroX Raw ADC | nothing, not even sensor.azimuth | 2 | nothing, not even MAG_CAL_PROGRESS.compass_id | 25 |
| MSP_FILTER_CONFIG.gyroMainLpfHz Hz | nothing, not even attitude.eYaw | 0 | nothing, not even SENSOR_OFFSETS.gyro_cal_z | 27 |
| MSP2_ADSB_VEHICLE_COUNT.count  | nothing, not even image.bands | 0 | nothing, not even OPEN_DRONE_ID_SYSTEM.area_count | 27 |
| MSP_WP_GETINFO.missionValid  | nothing, not even polyline.closed | 4 | nothing, not even TRAJECTORY_REPRESENTATION_WAYPOINTS.valid_points | 23 |
| MSP2_COMMON_SET_MOTOR_MIXER.rollWeight Scaled (0-4000) | nothing, not even attitude.eRoll | 4 | nothing, not even MANUAL_SETPOINT.roll rad/s | 22 |
| MSP2_INAV_OSD_LAYOUTS.itemPosition packed coords | nothing, not even event.how | 3 | nothing, not even VISION_POSITION_ESTIMATE.x m | 24 |
| MSP_POSITION_ESTIMATION_CONFIG.weightZGPSV Weight * 100 | nothing, not even point.lat | 2 | nothing, not even POSITION_TARGET_LOCAL_NED.vz m/s | 25 |
| MSP_FAILSAFE_CONFIG.failsafeThrottleLowDelay 0.1s | nothing, not even event.stale | 2 | nothing, not even HIL_CONTROLS.throttle | 25 |
| MSP2_COMMON_SETTING_INFO.maxValue  | nothing, not even image.size | 2 | nothing, not even MLRS_RADIO_LINK_FLOW_CONTROL.txbuf c% | 25 |
| MSP2_INAV_LOGIC_CONDITIONS.operandBValue  | nothing, not even link.uid | 10 | nothing, not even STORAGE_INFORMATION.storage_id | 16 |
| MSP2_INAV_GEOZONE.minAltitude cm | nothing, not even vertex.hae | 4 | nothing, not even OPEN_DRONE_ID_LOCATION.altitude_geodetic m | 22 |
| MSP2_RX_BIND.reserved_for_custom_use  | nothing, not even remarks.keywords | 4 | nothing, not even UAVCAN_NODE_STATUS.sub_mode | 22 |
| MSP_MODE_RANGES.modePermanentId ID | nothing, not even link.uid | 3 | nothing, not even FLIGHT_INFORMATION.flight_uuid | 23 |
| MSP_SET_RX_CONFIG.receiverType Enum | nothing, not even sensor.type | 8 | nothing, not even GPS2_RTK.rtk_receiver_id | 18 |
| MSP2_INAV_SET_MC_BRAKING.brakingBoostSpeedThreshold cm/s | nothing, not even track.speed | 3 | nothing, not even VFR_HUD.throttle % | 23 |
| MSP2_INAV_OSD_LAYOUTS.itemPosition packed coords | nothing, not even event.how | 3 | nothing, not even VISION_POSITION_ESTIMATE.x m | 23 |
| MSP_SET_CALIBRATION_DATA.magZeroY Raw ADC | nothing, not even sensor.azimuth | 2 | nothing, not even MAG_CAL_PROGRESS.compass_id | 24 |
| MSP2_INAV_SERVO_MIXER.p2Rate  | nothing, not even link.remarks | 2 | nothing, not even ADAP_TUNING.desired deg/s | 24 |
| MSP2_INAV_DRONECAN_ASYNC_REQUEST.nodeID  | nothing, not even link.uid | 2 | nothing, not even OPEN_DRONE_ID_MESSAGE_PACK.id_or_mac | 24 |
| MSP2_INAV_ESC_SRXL2_STATUS.motorCount  | nothing, not even image.bands | 2 | nothing, not even LOWEHEISER_GOV_EFI.efi_rpm rpm | 24 |
| MSP_NAV_POSHOLD.mcAltHoldThrottleType Enum | nothing, not even track.speed | 0 | nothing, not even COMPASSMOT_STATUS.throttle d% | 26 |
| MSP_SET_NAV_POSHOLD.mcHoverThrottle PWM | nothing, not even spin.roll | 0 | nothing, not even VFR_HUD.throttle % | 26 |
| MSP_SET_VTX_CONFIG.pitModeFreq  | nothing, not even link.remarks | 0 | nothing, not even STORAGE_INFORMATION.read_speed MiB/s | 26 |
| MSP2_BLACKBOX_CONFIG.blackboxSupported  | nothing, not even image.analysis | 20 | nothing, not even MISSION_ITEM_INT.current | 7 |
| MSP2_INAV_WIND.flags  | nothing, not even event.stale | 0 | nothing, not even WIND_COV.var_vert m/s | 26 |
| MSP_SET_LOOP_TIME.looptime PWM | nothing, not even spin.yaw | 0 | nothing, not even SENSOR_OFFSETS.gyro_cal_y | 26 |
| MSP_RC_DEADBAND.altHoldDeadband PWM | nothing, not even vertex.hae | 0 | nothing, not even HIGH_LATENCY2.target_altitude m | 26 |
| MSP_SET_RX_CONFIG.serialRxProvider Enum | nothing, not even sensor.type | 2 | nothing, not even SERIAL_CONTROL.device | 23 |
| MSP_DISPLAYPORT.subCommandData  | nothing, not even image.reason | 2 | nothing, not even TUNNEL.payload | 23 |
| MSP2_INAV_PROGRAMMING_PID.measurementValue  | nothing, not even image.source | 2 | nothing, not even AIRSPEED.id | 23 |
| MSP2_INAV_SET_PROGRAMMING_PID.measurementValue  | nothing, not even image.source | 2 | nothing, not even AIRSPEED.id | 23 |
| MSP2_INAV_MISC2.flightTimeSeconds Seconds | nothing, not even remarks.time | 2 | nothing, not even FLIGHT_INFORMATION.flight_uuid | 23 |
| MSP_SET_RX_CONFIG.midRc PWM | nothing, not even sensor.range | 2 | nothing, not even SENS_MPPT.mppt2_pwm us | 24 |
| MSP_GPSSVINFO.numChannels  | nothing, not even image.bands | 2 | nothing, not even RC_CHANNELS.chancount | 24 |
| MSP2_INAV_OUTPUT_MAPPING_EXT2.timerId  | nothing, not even link.uid | 6 | nothing, not even HIL_SENSOR.id | 20 |
| MSP2_COMMON_MOTOR_MIXER.motorMix Scaled (0-4000) | nothing, not even spin.roll | 2 | nothing, not even SET_ACTUATOR_CONTROL_TARGET.controls | 23 |
| MSP2_INAV_CUSTOM_OSD_ELEMENTS.maxTextLength  | nothing, not even image.height | 2 | nothing, not even GPS_INJECT_DATA.len bytes | 23 |
| MSP2_INAV_SERVO_MIXER.rate  | nothing, not even remarks.to | 1 | nothing, not even EFI_STATUS.fuel_flow cm^3/min | 25 |
| MSP2_INAV_SET_SERVO_MIXER.rate  | nothing, not even remarks.to | 1 | nothing, not even EFI_STATUS.fuel_flow cm^3/min | 25 |
| MSP_NAV_POSHOLD.maxAutoSpeed cm/s | nothing, not even track.speed | 7 | nothing, not even VISION_SPEED_ESTIMATE.x m/s | 19 |
| MSP_MISC.gpsSbasMode Enum | nothing, not even contact.modulation | 0 | nothing, not even HIGH_LATENCY.gps_fix_type | 25 |
| MSP2_INAV_MISC.gpsSbasMode Enum | nothing, not even contact.modulation | 0 | nothing, not even HIGH_LATENCY.gps_fix_type | 25 |
| MSP2_INAV_MIXER.motorStopOnLow  | nothing, not even image.analysis | 0 | nothing, not even HIL_CONTROLS.throttle | 25 |
| MSP2_INAV_OSD_ALARMS.adsbWarnDistance meters | nothing, not even contact.dsn | 0 | nothing, not even ADSB_VEHICLE.altitude_type | 25 |
| MSP2_ADSB_VEHICLE_LIST.totalHeartbeatMsgs  | nothing, not even image.bands | 0 | nothing, not even ADSB_VEHICLE.tslc s | 25 |
| MSP_VTX_CONFIG.vtxDeviceType  | nothing, not even sensor.type | 2 | nothing, not even SERIAL_CONTROL.device | 22 |
| MSP_SENSOR_CONFIG.magHardware  | nothing, not even sensor.azimuth | 2 | nothing, not even ESTIMATOR_STATUS.mag_ratio | 22 |
| MSP_SENSOR_CONFIG.accHardware  | nothing, not even sensor.type | 6 | nothing, not even RAW_IMU.xacc | 19 |
| MSP2_INAV_PROGRAMMING_PID.setpointType  | nothing, not even event.type | 6 | nothing, not even OPEN_DRONE_ID_SYSTEM.operator_location_type | 19 |
| MSP2_INAV_SET_PROGRAMMING_PID.setpointType  | nothing, not even event.type | 6 | nothing, not even OPEN_DRONE_ID_SYSTEM.operator_location_type | 19 |
| MSP2_INAV_EZ_TUNE.filterHz  | nothing, not even contact.freq | 6 | nothing, not even MLRS_RADIO_LINK_STATS.frequency2 Hz | 19 |
| MSP_WP_MISSION_LOAD.missionID  | nothing, not even remarks.source | 3 | nothing, not even UAVCAN_NODE_STATUS.sub_mode | 21 |
| MSP_WP_MISSION_SAVE.missionID  | nothing, not even remarks.source | 3 | nothing, not even UAVCAN_NODE_STATUS.sub_mode | 21 |
| MSP_SET_OSD_CONFIG.timerAlarm minutes | nothing, not even event.time | 9 | nothing, not even FLIGHT_INFORMATION.arming_time_utc us | 15 |
| MSP_INAV_PID.accLpfHz Hz | nothing, not even contact.freq | 2 | nothing, not even SENSOR_OFFSETS.accel_cal_z | 22 |
| MSP2_COMMON_SETTING_INFO.settingValue  | nothing, not even image.mime | 2 | nothing, not even LED_CONTROL.custom_len | 22 |
| MSP_SET_POSITION_ESTIMATION_CONFIG.weightXYGPSV Weight * 100 | nothing, not even point.lat | 6 | nothing, not even GPS_INPUT.vdop | 18 |
| MSP_SET_RX_CONFIG.rxMaxUsec PWM | nothing, not even event.qos | 0 | nothing, not even MLRS_RADIO_LINK_INFORMATION.rx_ser_data_rate | 24 |
| MSP_SET_OSD_CONFIG.itemPosition packed | nothing, not even event.how | 6 | nothing, not even LOCAL_POSITION_NED_COV.x m | 18 |
| MSP_SET_VTX_CONFIG.bandCount  | nothing, not even link.remarks | 0 | nothing, not even DEVICE_OP_READ.regstart | 24 |
| MSP_SET_VTX_CONFIG.channelCount  | nothing, not even link.remarks | 0 | nothing, not even DEVICE_OP_READ.regstart | 24 |
| MSP_FILTER_CONFIG.legacyGyroNotchHz  | nothing, not even event.stale | 0 | nothing, not even FOLLOW_TARGET.rates | 24 |
| MSP_FILTER_CONFIG.legacyGyroStage2LpfHz  | nothing, not even event.stale | 0 | nothing, not even FOLLOW_TARGET.rates | 24 |
| MSP_SET_FILTER_CONFIG.accNotchHz Hz | nothing, not even sensor.roll | 0 | nothing, not even VIBRATION.clipping_1 | 24 |
| MSP_PID_ADVANCED.legacyRollPitchItermIgnore  | nothing, not even event.stale | 0 | nothing, not even FOLLOW_TARGET.rates | 24 |
| MSP_PID_ADVANCED.legacyYawItermIgnore  | nothing, not even event.stale | 0 | nothing, not even FOLLOW_TARGET.rates | 24 |
| MSP_PID_ADVANCED.legacyYawPLimit  | nothing, not even event.stale | 0 | nothing, not even FOLLOW_TARGET.rates | 24 |
| MSP_PID_ADVANCED.legacyPidSumLimit  | nothing, not even event.stale | 0 | nothing, not even FOLLOW_TARGET.rates | 24 |
| MSP_MISC.legacyMinThrottle  | nothing, not even event.stale | 0 | nothing, not even FOLLOW_TARGET.rates | 24 |
| MSP_MISC.legacyGpsBaud  | nothing, not even event.stale | 0 | nothing, not even FOLLOW_TARGET.rates | 24 |
| MSP_MISC.legacyMwCurrentOut  | nothing, not even event.stale | 0 | nothing, not even FOLLOW_TARGET.rates | 24 |
| MSP_SERVO_CONFIGURATIONS.legacyReversedSources  | nothing, not even event.stale | 0 | nothing, not even FOLLOW_TARGET.rates | 24 |
| MSP_SERVO_MIX_RULES.legacyBox  | nothing, not even event.stale | 0 | nothing, not even FOLLOW_TARGET.rates | 24 |
| MSP2_INAV_MISC.legacyMinThrottle  | nothing, not even event.stale | 0 | nothing, not even FOLLOW_TARGET.rates | 24 |
| MSP2_INAV_MISC.legacyGpsBaud  | nothing, not even event.stale | 0 | nothing, not even FOLLOW_TARGET.rates | 24 |
| MSP2_INAV_SET_MISC.vbatScale Scale | nothing, not even track.eSlope | 0 | nothing, not even BATTERY_INFO.nominal_voltage V | 24 |
| MSP2_INAV_SET_BATTERY_CONFIG.vbatScale Scale | nothing, not even track.eSlope | 0 | nothing, not even BATTERY_INFO.nominal_voltage V | 24 |
| MSP2_INAV_MC_BRAKING.brakingSpeedThreshold cm/s | nothing, not even track.speed | 6 | nothing, not even AIS_VESSEL.velocity cm/s | 18 |
| MSP2_INAV_SELECT_BATTERY_PROFILE.batteryProfileIndex  | nothing, not even link.uid | 0 | nothing, not even BATTERY_STATUS.mode | 24 |
| MSP_SIMULATOR.osdRleData  | nothing, not even event.how | 6 | nothing, not even STATUSTEXT.text | 18 |
| MSP2_INAV_SET_LOGIC_CONDITIONS.operandAValue  | nothing, not even link.uid | 6 | nothing, not even OPEN_DRONE_ID_OPERATOR_ID.operator_id_type | 18 |
| MSP2_INAV_PROGRAMMING_PID.setpointValue  | nothing, not even link.uid | 6 | nothing, not even HIGH_LATENCY2.target_heading deg/2 | 18 |
| MSP2_INAV_SET_PROGRAMMING_PID.setpointValue  | nothing, not even link.uid | 6 | nothing, not even HIGH_LATENCY2.target_heading deg/2 | 18 |
| MSP2_INAV_LOGIC_CONDITIONS_SINGLE.operandAValue  | nothing, not even link.uid | 6 | nothing, not even OPEN_DRONE_ID_OPERATOR_ID.operator_id_type | 18 |
| MSP2_INAV_OUTPUT_MAPPING_EXT2.pinLabel  | nothing, not even image.type | 0 | nothing, not even LED_CONTROL.pattern | 24 |
| MSP2_INAV_GEOZONE_VERTEX.geozoneIndex Index | nothing, not even vertex.lon | 6 | nothing, not even HIL_STATE.lon degE7 | 18 |
| MSP2_INAV_SET_GEOZONE_VERTEX.geozoneIndex Index | nothing, not even vertex.lon | 6 | nothing, not even HIL_STATE.lon degE7 | 18 |
| MSP_SET_PID_ADVANCED.accelLimitRollPitch dps / 10 | nothing, not even sensor.roll | 3 | nothing, not even CONTROL_SYSTEM_STATE.roll_rate rad/s | 21 |
| MSP2_INAV_OUTPUT_MAPPING_EXT2.usageFlags  | nothing, not even event.time | 3 | nothing, not even OPEN_DRONE_ID_SYSTEM.timestamp s | 21 |
| MSP2_INAV_GEOZONE_VERTEX.vertexId Index | nothing, not even polyline.closed | 1 | nothing, not even CAMERA_STATUS.img_idx | 23 |
| MSP2_INAV_SET_GEOZONE_VERTEX.vertexId Index | nothing, not even polyline.closed | 1 | nothing, not even CAMERA_STATUS.img_idx | 23 |
| MSP_OSD_CONFIG.timerAlarm minutes | nothing, not even event.time | 6 | nothing, not even FLIGHT_INFORMATION.arming_time_utc us | 17 |
| MSP_STATUS_EX.cycleTime µs | nothing, not even spin.yaw | 0 | nothing, not even SYS_STATUS.load d% | 23 |
| MSP2_INAV_STATUS.cycleTime µs | nothing, not even spin.yaw | 0 | nothing, not even SYS_STATUS.load d% | 23 |
| MSP2_INAV_OSD_SET_ALARMS.rssiAlarm % | nothing, not even contact.modulation | 0 | nothing, not even MLRS_RADIO_LINK_STATS.tx_rssi2 | 23 |
| MSP2_INAV_OSD_SET_PREFERENCES.ahiReverseRoll  | nothing, not even sensor.roll | 6 | nothing, not even AHRS3.roll rad | 17 |
| MSP2_INAV_ESC_SRXL2_CALIBRATE.phase  | nothing, not even point.ce | 0 | nothing, not even MAG_CAL_PROGRESS.cal_status | 23 |
| MSP_SET_ADJUSTMENT_RANGE.rangeIndex  | nothing, not even sensor.range | 4 | nothing, not even MISSION_WRITE_PARTIAL_LIST.end_index | 19 |
| MSP_SET_RTH_AND_LAND_CONFIG.rthAltControlMode Enum | nothing, not even sensor.north | 0 | nothing, not even UALBERTA_SYS_STATUS.nav_mode | 23 |
| MSP_SET_ADJUSTMENT_RANGE.auxChannelIndex  | nothing, not even contact.modulation | 0 | nothing, not even HIL_ACTUATOR_CONTROLS.controls | 23 |
| MSP_FILTER_CONFIG.accNotchHz Hz | nothing, not even attitude.ePitch | 0 | nothing, not even VIBRATION.clipping_0 | 23 |
| MSP2_COMMON_SERIAL_CONFIG.mspBaudIndex  | nothing, not even contact.modulation | 0 | nothing, not even DATA_STREAM.message_rate Hz | 23 |
| MSP2_INAV_RATE_PROFILE.tpaBreakpoint  | nothing, not even remarks.time | 0 | nothing, not even VFR_HUD.throttle % | 23 |
| MSP2_INAV_MIXER.maxMotors  | nothing, not even track.speed | 0 | nothing, not even WINCH_STATUS.temperature degC | 23 |
| MSP2_ADSB_WARNING_VEHICLE_ICAO.isAlert Boolean | nothing, not even request.wilcoby | 0 | nothing, not even OBSTACLE_DISTANCE.distances cm | 23 |
| MSP2_INAV_DRONECAN_ASYNC_RESULT.state  | nothing, not even request.notify | 2 | nothing, not even ISBD_LINK_STATUS.rx_session_pending | 21 |
| MSP_NAV_POSHOLD.mcHoverThrottle PWM | nothing, not even spin.roll | 6 | nothing, not even VFR_HUD.throttle % | 16 |
| MSP_SET_POSITION_ESTIMATION_CONFIG.weightXYGPSP Weight * 100 | nothing, not even point.lat | 7 | nothing, not even GPS_INPUT.hdop | 16 |
| MSP_FAILSAFE_CONFIG.failsafeOffDelay 0.1s | nothing, not even request.wilcoby | 0 | nothing, not even LIMITS_STATUS.last_recovery ms | 22 |
| MSP_SET_OSD_CONFIG.distAlarm meters | nothing, not even vertex.hae | 0 | nothing, not even OBSTACLE_DISTANCE.distances cm | 22 |
| MSP_SET_VTX_CONFIG.band  | nothing, not even image.bands | 7 | nothing, not even ICAROUS_KINEMATIC_BANDS.type2 | 16 |
| MSP2_INAV_SET_TIMER_OUTPUT_MODE.outputMode  | nothing, not even event.opex | 0 | nothing, not even MANUAL_SETPOINT.manual_override_switch | 22 |
| MSP2_INAV_OSD_ALARMS.timerAlarm seconds | nothing, not even event.time | 7 | nothing, not even FLIGHT_INFORMATION.arming_time_utc us | 16 |
| MSP2_BLACKBOX_CONFIG.blackboxRateDenom  | nothing, not even event.qos | 0 | nothing, not even REQUEST_DATA_STREAM.req_message_rate Hz | 22 |
| MSP2_INAV_LOGIC_CONDITIONS_SINGLE.conditionIndex  | nothing, not even attitude.roll | 0 | nothing, not even PARAM_EXT_VALUE.param_index | 22 |
| MSP2_ADSB_LIMITS.distanceAlert m | nothing, not even sensor.range | 0 | nothing, not even ADSB_VEHICLE.altitude_type | 22 |
| MSP_SET_NAV_POSHOLD.maxManualSpeed cm/s | nothing, not even track.speed | 6 | nothing, not even VFR_HUD.throttle % | 16 |
| MSP_VTX_CONFIG.band  | nothing, not even image.bands | 6 | nothing, not even CELLULAR_STATUS.band_number | 16 |
| MSP_SENSOR_STATUS.accStatus Enum | nothing, not even sensor.roll | 6 | nothing, not even REXROTH_MOTION_PLATFORM.motion_status | 16 |
| MSP2_COMMON_SETTING_INFO.pgn  | nothing, not even link.uid | 6 | nothing, not even PARAM_REQUEST_READ.target_component | 16 |
| MSP2_COMMON_PG_LIST.pgn  | nothing, not even link.uid | 6 | nothing, not even PARAM_REQUEST_READ.target_component | 16 |
| MSP2_COMMON_SET_RADAR_POS.linkQuality 0-4 | nothing, not even link.remarks | 7 | nothing, not even SATCOM_LINK_STATUS.signal_quality | 15 |
| MSP2_INAV_TIMER_OUTPUT_MODE.timerIndex  | nothing, not even event.time | 6 | nothing, not even NAV_FILTER_BIAS.usec | 16 |
| MSP_RC_DEADBAND.deadband PWM | nothing, not even sensor.roll | 2 | nothing, not even ATTITUDE.roll rad | 20 |
| MSP2_SENSOR_GPS.min  | nothing, not even event.start | 2 | nothing, not even NAV_FILTER_BIAS.usec | 20 |
| MSP_SET_NAV_POSHOLD.maxAutoSpeed cm/s | nothing, not even track.speed | 6 | nothing, not even VFR_HUD.throttle % | 15 |
| MSP_SET_SENSOR_CONFIG.baroHardware  | nothing, not even sensor.elevation | 0 | nothing, not even SENSOR_OFFSETS.raw_press | 21 |
| MSP2_INAV_OSD_SET_PREFERENCES.units  | nothing, not even contact.callsign | 0 | nothing, not even OSD_PARAM_CONFIG.increment | 21 |
| MSP_NAV_POSHOLD.mcMaxBankAngle degrees | nothing, not even attitude.yaw | 3 | nothing, not even GIMBAL_MANAGER_INFORMATION.yaw_max rad | 19 |
| MSP_SET_FAILSAFE_CONFIG.failsafeRecoveryDelay 0.1s | nothing, not even event.stale | 2 | nothing, not even HIGH_LATENCY.failsafe | 20 |
| MSP2_INAV_MC_BRAKING.brakingBankAngle degrees | nothing, not even image.fov | 2 | nothing, not even SET_VELOCITY_LIMITS.yaw_rate_limit rad/s | 20 |
| MSP2_INAV_OSD_SET_LAYOUT_ITEM.itemPosition Coordinates | nothing, not even event.how | 2 | nothing, not even TARGET_RELATIVE.y m | 20 |
| MSP2_INAV_SERVO_MIXER.p2Speed  | nothing, not even track.speed | 2 | nothing, not even VISION_SPEED_ESTIMATE.x m/s | 20 |
| MSP2_INAV_GEOZONE.vertexCount  | nothing, not even polyline.closed | 7 | nothing, not even TRAJECTORY_REPRESENTATION_BEZIER.valid_points | 14 |
| MSP2_COMMON_SERIAL_CONFIG.identifier  | nothing, not even request.notify | 0 | nothing, not even SERIAL_CONTROL.device | 21 |
| MSP2_COMMON_SET_SERIAL_CONFIG.identifier  | nothing, not even request.notify | 0 | nothing, not even SERIAL_CONTROL.device | 21 |
| MSP2_INAV_MIXER.motorDirectionInverted  | nothing, not even sensor.azimuth | 6 | nothing, not even ESC_STATUS.rpm rpm | 15 |
| MSP_POSITION_ESTIMATION_CONFIG.useGPSVelNED Boolean | nothing, not even image.georegistered | 2 | nothing, not even AIRSPEED_AUTOCAL.vx m/s | 19 |
| MSP_FAILSAFE_CONFIG.failsafeMinDistance cm | nothing, not even point.ce | 2 | nothing, not even OBSTACLE_DISTANCE_3D.min_distance m | 19 |
| MSP_INAV_PID.headingHoldRateLimit deg/s | nothing, not even spin.roll | 2 | nothing, not even RADIO_CALIBRATION.gyro | 19 |
| MSP_SET_NAV_POSHOLD.mcMaxBankAngle degrees | nothing, not even image.fov | 4 | nothing, not even GIMBAL_MANAGER_INFORMATION.roll_max rad | 16 |
| MSP2_INAV_MC_BRAKING.brakingDisengageSpeed cm/s | nothing, not even track.speed | 4 | nothing, not even VFR_HUD.groundspeed m/s | 16 |
| MSP2_INAV_EZ_TUNE_SET.filterHz  | nothing, not even contact.freq | 4 | nothing, not even CAN_FILTER_MODIFY.operation | 16 |
| MSP_VTX_CONFIG.pitMode  | nothing, not even polyline.closed | 2 | nothing, not even EXTENDED_SYS_STATE.vtol_state | 18 |
| MSP2_INAV_RATE_PROFILE.manualRcExpo  | nothing, not even sensor.roll | 2 | nothing, not even ATTITUDE_TARGET.body_roll_rate rad/s | 18 |
| MSP_LED_COLORS.hue  | nothing, not even image.bands | 2 | nothing, not even LED_STRIP_CONFIG.colors | 19 |
| MSP_SET_LED_COLORS.hue  | nothing, not even image.bands | 2 | nothing, not even LED_STRIP_CONFIG.colors | 19 |
| MSP_VTX_CONFIG.channel  | nothing, not even contact.dsn | 2 | nothing, not even HIL_RC_INPUTS_RAW.chan7_raw us | 19 |
| MSP_VTX_CONFIG.powerCount  | nothing, not even contact.freq | 2 | nothing, not even SENS_POWER_BOARD.pwr_brd_digital_volt V | 19 |
| MSP_SET_PID_ADVANCED.reserved1  | nothing, not even remarks.source | 2 | nothing, not even COMMAND_INT.current | 19 |
| MSP_SIMULATOR.gpsCourse  | nothing, not even point.lat | 2 | nothing, not even GPS2_RAW.vel cm/s | 19 |
| MSP_SET_CURRENT_METER_CONFIG.scale 0.1 mV/A | nothing, not even track.speed | 0 | nothing, not even GENERATOR_STATUS.bat_current_setpoint A | 20 |
| MSP_RX_CONFIG.receiverType Enum | nothing, not even contact.modulation | 4 | nothing, not even MLRS_RADIO_LINK_INFORMATION.rx_power dBm | 16 |
| MSP2_INAV_GEOZONE.shape  | nothing, not even point.ce | 11 | nothing, not even TARGET_SET_COORD.radius m | 8 |
| MSP2_INAV_SET_GEOZONE.shape  | nothing, not even point.ce | 11 | nothing, not even TARGET_SET_COORD.radius m | 8 |
| MSP_FAILSAFE_CONFIG.failsafeDelay 0.1s | nothing, not even event.stale | 2 | nothing, not even HIGH_LATENCY.failsafe | 17 |
| MSP_SET_FW_CONFIG.maxClimbAngle degrees | nothing, not even track.slope | 2 | nothing, not even HIGH_LATENCY2.climb_rate dm/s | 18 |
| MSP_SET_FAILSAFE_CONFIG.failsafeMinDistanceProc Enum | nothing, not even point.ce | 2 | nothing, not even HIGH_LATENCY.failsafe | 18 |
| MSP_SET_PID_ADVANCED.accelLimitYaw dps / 10 | nothing, not even attitude.eYaw | 2 | nothing, not even CONTROL_SYSTEM_STATE.yaw_rate rad/s | 18 |
| MSP2_INAV_SERVO_MIXER.p2TargetChannel  | nothing, not even contact.modulation | 2 | nothing, not even STORM32_GIMBAL_MANAGER_STATUS.profile | 18 |
| MSP2_INAV_SET_MISC.gpsSbasMode Enum | nothing, not even contact.modulation | 0 | nothing, not even GPS2_RAW.fix_type | 20 |
| MSP2_INAV_RATE_PROFILE.stabRcExpo  | nothing, not even sensor.roll | 6 | nothing, not even MANUAL_CONTROL.t | 14 |
| MSP2_INAV_OSD_ALARMS.distAlarm meters | nothing, not even sensor.range | 0 | nothing, not even DISTANCE_SENSOR.min_distance cm | 20 |
| MSP2_INAV_OSD_PREFERENCES.mainVoltageDecimals  | nothing, not even image.resolution | 0 | nothing, not even SENS_POWER_BOARD.pwr_brd_digital_volt V | 20 |
| MSP2_INAV_SET_TEMP_SENSOR_CONFIG.alarmMax 0.1°C | nothing, not even sensor.model | 0 | nothing, not even CAMERA_THERMAL_RANGE.max degC | 20 |
| MSP2_SET_PID.D  | nothing, not even spin.yaw | 0 | nothing, not even ADAP_TUNING.f_dot | 20 |
| MSP_FAILSAFE_CONFIG.failsafeMinDistanceProc Enum | nothing, not even point.ce | 4 | nothing, not even GIMBAL_DEVICE_ATTITUDE_STATUS.failure_flags | 15 |
| MSP_SET_POSITION_ESTIMATION_CONFIG.weightZBaroP Weight * 100 | nothing, not even sensor.range | 2 | nothing, not even MISSION_ITEM_INT.z | 17 |
| MSP2_SENSOR_GPS.hour  | nothing, not even event.time | 2 | nothing, not even COMMAND_LONG_STAMPED.utc_time | 17 |
| MSP2_INAV_SET_LED_STRIP_CONFIG_EX.ledConfig  | nothing, not even image.reason | 2 | nothing, not even AUTOPILOT_VERSION.flight_sw_version | 17 |
| MSP_OSD_CONFIG.osdDriverType Enum | nothing, not even event.opex | 0 | nothing, not even OSD_PARAM_SHOW_CONFIG.osd_screen | 19 |
| MSP_SIMULATOR.simulatorVersion  | nothing, not even sensor.model | 0 | nothing, not even UAVCAN_NODE_INFO.sw_version_major | 19 |
| MSP_INAV_PID.reserved1  | nothing, not even remarks.source | 0 | nothing, not even COMMAND_INT.autocontinue | 19 |
| MSP_INAV_PID.reserved2  | nothing, not even remarks.source | 0 | nothing, not even COMMAND_INT.autocontinue | 19 |
| MSP_INAV_PID.reserved3  | nothing, not even remarks.source | 0 | nothing, not even COMMAND_INT.autocontinue | 19 |
| MSP_INAV_PID.reserved4  | nothing, not even remarks.source | 0 | nothing, not even COMMAND_INT.autocontinue | 19 |
| MSP_RTH_AND_LAND_CONFIG.minRthDistance cm | nothing, not even sensor.range | 0 | nothing, not even DISTANCE_SENSOR.min_distance cm | 19 |
| MSP_SET_RTH_AND_LAND_CONFIG.rthAllowLanding Boolean | nothing, not even event.access | 0 | nothing, not even AUTOPILOT_STATE_FOR_GIMBAL_DEVICE.landed_state | 19 |
| MSP_SET_RX_CONFIG.rxMinUsec PWM | nothing, not even event.qos | 0 | nothing, not even MLRS_RADIO_LINK_INFORMATION.rx_power dBm | 19 |
| MSP_VTXTABLE_POWERLEVEL.powerValue  | nothing, not even contact.freq | 0 | nothing, not even GENERATOR_STATUS.power_generated W | 19 |
| MSP2_SENSOR_COMPASS.magZ mGauss | nothing, not even track.slope | 0 | nothing, not even PID_TUNING.D | 19 |
| MSP2_INAV_SET_MISC.capacityValue mAh/mWh | nothing, not even image.mimecsv | 0 | nothing, not even SENS_BATMON.current mA | 19 |
| MSP2_INAV_SET_MISC.capacityCritical mAh/mWh | nothing, not even event.stale | 0 | nothing, not even BATTERY_STATUS.mode | 19 |
| MSP2_INAV_SET_BATTERY_CONFIG.capacityValue mAh/mWh | nothing, not even image.mimecsv | 0 | nothing, not even SENS_BATMON.current mA | 19 |
| MSP2_INAV_SET_BATTERY_CONFIG.capacityCritical mAh/mWh | nothing, not even event.stale | 0 | nothing, not even BATTERY_STATUS.mode | 19 |
| MSP2_INAV_MC_BRAKING.brakingBoostTimeout ms | nothing, not even event.stale | 0 | nothing, not even SERIAL_CONTROL.timeout ms | 19 |
| MSP2_INAV_PROGRAMMING_PID.measurementType  | nothing, not even sensor.type | 6 | nothing, not even OPEN_DRONE_ID_OPERATOR_ID.operator_id_type | 13 |
| MSP2_INAV_SET_PROGRAMMING_PID.measurementType  | nothing, not even sensor.type | 6 | nothing, not even OPEN_DRONE_ID_OPERATOR_ID.operator_id_type | 13 |
| MSP2_ADSB_LIMITS.ignorePlaneAboveMeLimit m | nothing, not even vertex.hae | 0 | nothing, not even ADSB_VEHICLE.altitude_type | 19 |
| MSP_RTH_AND_LAND_CONFIG.rthTailFirst Boolean | nothing, not even polyline.closed | 2 | nothing, not even GLOBAL_POSITION_SENSOR.flags | 16 |
| MSP_SDCARD_SUMMARY.fsError  | nothing, not even image.size | 2 | nothing, not even ONBOARD_COMPUTER_STATUS.storage_type | 16 |
| MSP2_INAV_PROGRAMMING_PID.enabled  | nothing, not even image.analysis | 2 | nothing, not even MISSION_ITEM_INT.current | 16 |
| MSP2_INAV_SET_RATE_DYNAMICS.correctionCenter % | nothing, not even point.ce | 2 | nothing, not even FIGURE_EIGHT_EXECUTION_STATUS.y | 16 |
| MSP2_INAV_CUSTOM_OSD_ELEMENTS.maxParts  | nothing, not even contact.phone | 2 | nothing, not even SCRIPT_COUNT.count | 16 |
| MSP2_INAV_ESC_SRXL2_STATUS.portCount  | nothing, not even image.bands | 2 | nothing, not even SERVO_OUTPUT_RAW.port | 16 |
| MSP_SET_NAV_POSHOLD.maxAutoClimbRate cm/s | nothing, not even contact.freq | 0 | nothing, not even HIGH_LATENCY2.climb_rate dm/s | 18 |
| MSP_SET_CURRENT_METER_CONFIG.offset mV | nothing, not even sensor.azimuth | 0 | nothing, not even GENERATOR_STATUS.bat_current_setpoint A | 18 |
| MSP_ADJUSTMENT_RANGES.adjustmentIndex  | nothing, not even image.bands | 0 | nothing, not even PARAM_EXT_VALUE.param_index | 18 |
| MSP_SET_RX_MAP.rcMap  | nothing, not even image.reason | 0 | nothing, not even PARAM_MAP_RC.param_index | 18 |
| MSP_LOOP_TIME.looptime PWM | nothing, not even spin.yaw | 0 | nothing, not even COMMAND_LONG_STAMPED.vehicle_timestamp | 18 |
| MSP_STATUS.cycleTime µs | nothing, not even event.time | 0 | nothing, not even SYS_STATUS.load d% | 18 |
| MSP_SET_MISC.minCommand PWM | nothing, not even sensor.range | 0 | nothing, not even SENS_MPPT.mppt2_pwm us | 18 |
| MSP2_COMMON_SETTING_INFO.lookupNames  | nothing, not even event.how | 0 | nothing, not even AVAILABLE_MODES.mode_name | 18 |
| MSP2_SENSOR_COMPASS.magY mGauss | nothing, not even attitude.roll | 0 | nothing, not even PID_TUNING.I | 18 |
| MSP2_INAV_MC_BRAKING.brakingTimeout ms | nothing, not even event.stale | 0 | nothing, not even COLLISION.time_to_minimum_delta s | 18 |
| MSP2_INAV_SET_TEMP_SENSOR_CONFIG.alarmMin 0.1°C | nothing, not even sensor.model | 0 | nothing, not even CAMERA_THERMAL_RANGE.min degC | 18 |
| MSP2_INAV_MC_BRAKING.brakingBoostDisengageSpeed cm/s | nothing, not even track.speed | 2 | nothing, not even VFR_HUD.throttle % | 15 |
| MSP_DATAFLASH_SUMMARY.sectorCount  | nothing, not even image.bands | 2 | nothing, not even ONBOARD_COMPUTER_STATUS.storage_total MiB | 16 |
| MSP_SET_VTX_CONFIG.lowPowerDisarm  | nothing, not even image.north | 2 | nothing, not even REQUEST_DATA_STREAM.start_stop | 16 |
| MSP2_INAV_SET_RATE_DYNAMICS.sensitivityCenter % | nothing, not even sensor.range | 2 | nothing, not even HIGH_LATENCY.heading_sp cdeg | 16 |
| MSP2_INAV_EZ_TUNE_SET.response  | nothing, not even event.type | 2 | nothing, not even AIRLINK_AUTH_RESPONSE.resp_type | 16 |
| MSP_RTH_AND_LAND_CONFIG.rthClimbIgnoreEmerg Boolean | nothing, not even contact.callsign | 0 | nothing, not even GIMBAL_DEVICE_SET_ATTITUDE.flags | 17 |
| MSP_SET_RC_TUNING.rcExpo  | nothing, not even event.opex | 0 | nothing, not even RC_CHANNELS_SCALED.chan8_scaled | 17 |
| MSP2_INAV_SET_RATE_PROFILE.stabRcExpo  | nothing, not even event.opex | 0 | nothing, not even RC_CHANNELS_SCALED.chan8_scaled | 17 |
| MSP_SET_RC_TUNING.rcYawExpo  | nothing, not even attitude.yaw | 2 | nothing, not even POSITION_TARGET_LOCAL_NED.yaw_rate rad/s | 15 |
| MSP2_INAV_TIMER_OUTPUT_MODE.timerIndex  | nothing, not even event.time | 2 | nothing, not even GENERATOR_STATUS.runtime s | 15 |
| MSP_PIDNAMES.pidNamesString  | nothing, not even remarks.source | 2 | nothing, not even SCRIPT_ITEM.name | 15 |
| MSP2_INAV_MAG_UNALIGNED.magADCUnaligned  | nothing, not even event.how | 2 | nothing, not even ORBIT_EXECUTION_STATUS.frame | 15 |
| MSP_SET_MISC.gpsSbasMode Enum | nothing, not even contact.modulation | 1 | nothing, not even GPS2_RAW.fix_type | 16 |
| MSP_RTH_AND_LAND_CONFIG.rthClimbFirst Boolean | nothing, not even spin.roll | 0 | nothing, not even HIGH_LATENCY.climb_rate m/s | 17 |
| MSP2_INAV_SET_MIXER.platformType  | nothing, not even link.mime | 1 | nothing, not even OSD_PARAM_SHOW_CONFIG_REPLY.config_type | 15 |
| MSP2_INAV_MIXER.platformType  | nothing, not even link.mime | 1 | nothing, not even OSD_PARAM_SHOW_CONFIG_REPLY.config_type | 16 |
| MSP_DATAFLASH_SUMMARY.flashReady  | nothing, not even image.analysis | 6 | nothing, not even STORAGE_INFORMATION.used_capacity MiB | 10 |
| MSP2_INAV_SET_PROGRAMMING_PID.pidIndex  | nothing, not even link.uid | 2 | nothing, not even GOPRO_GET_RESPONSE.cmd_id | 14 |
| MSP_BOARD_INFO.osdSupport  | nothing, not even event.opex | 0 | nothing, not even OSD_PARAM_SHOW_CONFIG.osd_screen | 16 |
| MSP_BOARD_INFO.commCapabilities Bitmask | nothing, not even contact.modulation | 0 | nothing, not even HIL_ACTUATOR_CONTROLS.flags | 16 |
| MSP_SET_INAV_PID.legacyGyroLpf  | nothing, not even sensor.roll | 0 | nothing, not even AHRS.omegaIz rad/s | 16 |
| MSP_SET_RTH_AND_LAND_CONFIG.landSlowdownMaxAlt cm | nothing, not even track.eSpeed | 0 | nothing, not even GPS2_RAW.vel cm/s | 16 |
| MSP_MODE_RANGES.rangeStartStep step | nothing, not even spin.yaw | 0 | nothing, not even SENS_MPPT.mppt2_pwm us | 16 |
| MSP_SET_MODE_RANGE.rangeStartStep step | nothing, not even spin.yaw | 0 | nothing, not even SENS_MPPT.mppt2_pwm us | 16 |
| MSP_SET_CURRENT_METER_CONFIG.capacity mAh (legacy) | nothing, not even image.mime | 0 | nothing, not even STORAGE_INFORMATION.used_capacity MiB | 16 |
| MSP_ADJUSTMENT_RANGES.rangeStartStep step | nothing, not even spin.yaw | 0 | nothing, not even SENS_MPPT.mppt2_pwm us | 16 |
| MSP_SET_ADJUSTMENT_RANGE.rangeStartStep step | nothing, not even spin.yaw | 0 | nothing, not even SENS_MPPT.mppt2_pwm us | 16 |
| MSP_RX_MAP.rcMap  | nothing, not even image.reason | 0 | nothing, not even HIL_ACTUATOR_CONTROLS.controls | 16 |
| MSP_SET_ADVANCED_CONFIG.motorPwmProtocol Enum | nothing, not even attitude.yaw | 0 | nothing, not even SENS_MPPT.mppt3_pwm us | 16 |
| MSP_SET_SENSOR_CONFIG.accHardware  | nothing, not even sensor.azimuth | 0 | nothing, not even VIBRATION.clipping_1 | 16 |
| MSP_SET_SERVO_MIX_RULE.ruleIndex Index | nothing, not even attitude.roll | 0 | nothing, not even SERVO_OUTPUT_RAW.servo9_raw us | 16 |
| MSP2_COMMON_SET_RADAR_POS.poiIndex Index | nothing, not even link.uid | 0 | nothing, not even RAW_RPM.index | 16 |
| MSP2_COMMON_SET_RADAR_POS.state  | nothing, not even request.to | 0 | nothing, not even RWS_STATE.arming_state | 16 |
| MSP2_INAV_MISC.minCommand PWM | nothing, not even ellipse.minor | 0 | nothing, not even PARAM_MAP_RC.param_value_min | 16 |
| MSP2_INAV_SET_BATTERY_CONFIG.currentOffset mV | nothing, not even remarks.time | 0 | nothing, not even SENSOR_OFFSETS.mag_ofs_x | 16 |
| MSP2_INAV_SET_RATE_PROFILE.manualRcExpo  | nothing, not even event.opex | 0 | nothing, not even HIL_RC_INPUTS_RAW.chan8_raw us | 16 |
| MSP2_INAV_OSD_SET_ALARMS.baroTempMaxAlarm degrees C | nothing, not even event.time | 0 | nothing, not even CAMERA_THERMAL_RANGE.max degC | 16 |
| MSP2_INAV_OSD_PREFERENCES.statsEnergyUnit  | nothing, not even event.opex | 0 | nothing, not even BATTERY_STATUS.energy_consumed hJ | 16 |
| MSP2_INAV_OSD_SET_PREFERENCES.mainVoltageDecimals  | nothing, not even ellipse.minor | 0 | nothing, not even SENS_POWER_BOARD.pwr_brd_digital_volt V | 16 |
| MSP2_BLACKBOX_CONFIG.blackboxDevice  | nothing, not even remarks.keywords | 0 | nothing, not even DEVICE_OP_READ.busname | 16 |
| MSP2_BLACKBOX_CONFIG.blackboxRateNum  | nothing, not even event.qos | 0 | nothing, not even REQUEST_DATA_STREAM.req_message_rate Hz | 16 |
| MSP2_INAV_SET_SERVO_MIXER.ruleIndex  | nothing, not even attitude.roll | 0 | nothing, not even SERVO_OUTPUT_RAW.servo9_raw us | 16 |
| MSP2_INAV_SET_LOGIC_CONDITIONS.conditionIndex  | nothing, not even request.priority | 0 | nothing, not even PARAM_EXT_VALUE.param_index | 16 |
| MSP2_ADSB_VEHICLE.index  | nothing, not even contact.dsn | 0 | nothing, not even UAVIONIX_ADSB_OUT_CFG_REGISTRATION.registration | 16 |
| MSP2_INAV_SAFEHOME.enabled  | nothing, not even image.georegistered | 3 | nothing, not even MISSION_ITEM_INT.current | 13 |
| MSP_MODE_RANGES.rangeEndStep step | nothing, not even sensor.range | 2 | nothing, not even DIGICAM_CONTROL.zoom_step | 14 |
| MSP_SET_MODE_RANGE.rangeEndStep step | nothing, not even sensor.range | 2 | nothing, not even DIGICAM_CONTROL.zoom_step | 14 |
| MSP_ADJUSTMENT_RANGES.rangeEndStep step | nothing, not even sensor.range | 2 | nothing, not even DIGICAM_CONTROL.zoom_step | 14 |
| MSP_SET_ADJUSTMENT_RANGE.rangeEndStep step | nothing, not even sensor.range | 2 | nothing, not even DIGICAM_CONTROL.zoom_step | 14 |
| MSP_VTXTABLE_POWERLEVEL.powerLevelIndex  | nothing, not even dxf.level | 2 | nothing, not even PARAM_EXT_VALUE.param_index | 14 |
| MSP2_INAV_CUSTOM_OSD_ELEMENTS.maxElements  | nothing, not even contact.phone | 2 | nothing, not even SCRIPT_COUNT.count | 14 |
| MSP2_INAV_QUERY_OUTPUT_ASSIGNMENT.timerId Index | nothing, not even event.time | 2 | nothing, not even GENERATOR_STATUS.runtime s | 14 |
| MSP_API_VERSION.apiVersionMajor  | nothing, not even image.analysis | 0 | nothing, not even UAVCAN_NODE_INFO.sw_version_major | 15 |
| MSP_SET_OSD_CONFIG.selector  | nothing, not even request.authority | 0 | nothing, not even OSD_PARAM_SHOW_CONFIG_REPLY.result | 15 |
| MSP_ADVANCED_CONFIG.legacyGyroSync  | nothing, not even request.to | 0 | nothing, not even FOLLOW_TARGET.rates | 15 |
| MSP_FILTER_CONFIG.bfCompatDtermNotchHz  | nothing, not even request.to | 0 | nothing, not even FOLLOW_TARGET.rates | 15 |
| MSP_FILTER_CONFIG.bfCompatGyroNotch2Hz  | nothing, not even request.to | 0 | nothing, not even FOLLOW_TARGET.rates | 15 |
| MSP_PID_ADVANCED.bfCompatDeltaMethod  | nothing, not even request.to | 0 | nothing, not even FOLLOW_TARGET.rates | 15 |
| MSP_PID_ADVANCED.bfCompatVbatPidComp  | nothing, not even request.to | 0 | nothing, not even FOLLOW_TARGET.rates | 15 |
| MSP_PID_ADVANCED.bfCompatSetpointRelaxRatio  | nothing, not even request.to | 0 | nothing, not even FOLLOW_TARGET.rates | 15 |
| MSP_PID_ADVANCED.bfCompatItermThrottleGain  | nothing, not even request.to | 0 | nothing, not even FOLLOW_TARGET.rates | 15 |
| MSP2_COMMON_SET_RADAR_POS.heading degrees | nothing, not even link.relation | 0 | nothing, not even AIS_VESSEL.heading cdeg | 15 |
| MSP2_INAV_SERVO_MIXER.p2ConditionId  | nothing, not even event.uid | 0 | nothing, not even STORM32_GIMBAL_MANAGER_STATUS.profile | 15 |
| MSP2_INAV_SET_LOGIC_CONDITIONS.operandBValue  | nothing, not even link.uid | 4 | nothing, not even AUTOPILOT_VERSION.product_id | 11 |
| MSP2_INAV_LOGIC_CONDITIONS_SINGLE.operandBValue  | nothing, not even link.uid | 4 | nothing, not even AUTOPILOT_VERSION.product_id | 11 |
| MSP2_INAV_GEOZONE.geozoneIndex  | nothing, not even image.georegistered | 4 | nothing, not even PARAM_EXT_VALUE.param_index | 11 |
| MSP2_INAV_SET_GEOZONE.geozoneIndex  | nothing, not even image.georegistered | 4 | nothing, not even PARAM_EXT_VALUE.param_index | 11 |
| MSP_SET_SENSOR_CONFIG.rangefinderHardware  | nothing, not even sensor.range | 7 | nothing, not even RANGING_BEACON.status | 9 |
| MSP_ADJUSTMENT_RANGES.auxChannelIndex  | nothing, not even contact.modulation | 2 | nothing, not even PARAM_MAP_RC.parameter_rc_channel_index | 13 |
| MSP2_INAV_SET_TIMER_OUTPUT_MODE.timerIndex  | nothing, not even event.time | 2 | nothing, not even RAW_RPM.index | 14 |
| MSP2_INAV_OUTPUT_ASSIGNMENT.outputIndex Index | nothing, not even event.time | 2 | nothing, not even TARGET_HANDOVER.detected_first_usec us | 14 |
| MSP2_INAV_QUERY_OUTPUT_ASSIGNMENT.outputIndex Index | nothing, not even event.time | 2 | nothing, not even TARGET_HANDOVER.detected_first_usec us | 14 |
| MSP_INAV_PID.legacyAsyncProcessing  | nothing, not even event.stale | 0 | nothing, not even COMMAND_INT.autocontinue | 15 |
| MSP_INAV_PID.legacyAsyncValue1  | nothing, not even event.stale | 0 | nothing, not even COMMAND_INT.autocontinue | 15 |
| MSP_INAV_PID.legacyAsyncValue2  | nothing, not even event.stale | 0 | nothing, not even COMMAND_INT.autocontinue | 15 |
| MSP_INAV_PID.legacyYawJumpLimit  | nothing, not even event.stale | 0 | nothing, not even COMMAND_INT.autocontinue | 15 |
| MSP_GPSSVINFO.hdopHundredsDigit  | nothing, not even contact.dsn | 0 | nothing, not even GPS2_RAW.eph | 15 |
| MSP2_INAV_SET_MISC.capacityWarning mAh/mWh | nothing, not even remarks.time | 0 | nothing, not even BATTERY_STATUS.fault_bitmask | 15 |
| MSP2_INAV_SET_BATTERY_CONFIG.capacityWarning mAh/mWh | nothing, not even remarks.time | 0 | nothing, not even BATTERY_STATUS.fault_bitmask | 15 |
| MSP2_INAV_OSD_ALARMS.currentAlarm A | nothing, not even request.wilcoby | 0 | nothing, not even SENS_POWER.adc121_cspb_amp A | 15 |
| MSP2_INAV_OSD_SET_ALARMS.baroTempMinAlarm degrees C | nothing, not even event.time | 0 | nothing, not even SENSOR_OFFSETS.raw_temp | 15 |
| MSP2_INAV_RATE_DYNAMICS.correctionCenter % | nothing, not even point.ce | 0 | nothing, not even MAG_CAL_REPORT.scale_factor | 15 |
| MSP2_INAV_OSD_UPDATE_POSITION.itemPosition Coordinates | nothing, not even event.how | 0 | nothing, not even LOCAL_POSITION_NED_COV.x m | 15 |
| MSP_TX_INFO.rtcDateTimeIsSet  | nothing, not even image.georegistered | 6 | nothing, not even FLIGHT_INFORMATION.arming_time_utc us | 9 |
| MSP2_ADSB_VEHICLE_LIST.ttl  | nothing, not even remarks.keywords | 7 | nothing, not even ADSB_VEHICLE.tslc s | 8 |
| MSP2_INAV_SET_MIXER.motorDirectionInverted  | nothing, not even sensor.north | 3 | nothing, not even DISTANCE_SENSOR.orientation | 11 |
| MSP2_INAV_SET_FW_APPROACH.approachDirection Enum | nothing, not even track.course | 3 | nothing, not even WIND.direction deg | 11 |
| MSP_SET_POSITION_ESTIMATION_CONFIG.useGPSVelNED Boolean | nothing, not even image.georegistered | 0 | nothing, not even CAMERA_FEEDBACK.flags | 14 |
| MSP2_INAV_SET_BATTERY_CONFIG.currentScale 0.1 mV/A | nothing, not even track.speed | 0 | nothing, not even SENS_BATMON.current mA | 14 |
| MSP2_INAV_EZ_TUNE.damping  | nothing, not even attitude.ePitch | 0 | nothing, not even VIBRATION.vibration_z | 14 |
| MSP2_INAV_EZ_TUNE_SET.rate  | nothing, not even request.priority | 0 | nothing, not even RADIO_CALIBRATION.throttle | 14 |
| MSP_SET_FW_CONFIG.maxDiveAngle degrees | nothing, not even image.fov | 2 | nothing, not even GIMBAL_DEVICE_INFORMATION.pitch_max rad | 11 |
| MSP_SET_OSD_CONFIG.units Enum | nothing, not even image.resolution | 2 | nothing, not even FUEL_STATUS.fuel_type | 11 |
| MSP2_INAV_SET_RATE_PROFILE.stabRcYawExpo  | nothing, not even attitude.yaw | 2 | nothing, not even POSITION_TARGET_LOCAL_NED.yaw_rate rad/s | 11 |
| MSP_OSD_CHAR_WRITE.address  | nothing, not even event.how | 2 | nothing, not even CAMERA_FEEDBACK.img_idx | 12 |
| MSP_VTX_CONFIG.vtxReady  | nothing, not even image.analysis | 2 | nothing, not even EXTENDED_SYS_STATE.vtol_state | 12 |
| MSP_SET_FILTER_CONFIG.legacyGyroNotchHz  | nothing, not even image.size | 2 | nothing, not even LINK_NODE_STATUS.rx_parse_err bytes | 12 |
| MSP_SET_FILTER_CONFIG.legacyGyroNotchCutoff  | nothing, not even image.size | 2 | nothing, not even LINK_NODE_STATUS.rx_parse_err bytes | 12 |
| MSP_SET_INAV_PID.accLpfHz Hz | nothing, not even contact.freq | 0 | nothing, not even VIBRATION.clipping_1 | 14 |
| MSP_SET_RTH_AND_LAND_CONFIG.rthClimbFirst Boolean | nothing, not even polyline.closed | 0 | nothing, not even HIGH_LATENCY.climb_rate m/s | 14 |
| MSP_RX_CONFIG.spektrumSatBind Count/Flag | nothing, not even contact.modulation | 0 | nothing, not even UAVIONIX_ADSB_OUT_CONTROL.x_bit | 14 |
| MSP_FAILSAFE_CONFIG.legacyKillSwitch  | nothing, not even image.georegistered | 0 | nothing, not even GLOBAL_POSITION_SENSOR.flags | 14 |
| MSP_SET_RC_DEADBAND.deadband PWM | nothing, not even event.stale | 0 | nothing, not even RC_CHANNELS_OVERRIDE.chan2_raw us | 14 |
| MSP_SERVO_MIX_RULES.rate % | nothing, not even spin.pitch | 0 | nothing, not even RAW_RPM.frequency rpm | 14 |
| MSP_SET_SERVO_MIX_RULE.rate % | nothing, not even spin.pitch | 0 | nothing, not even RAW_RPM.frequency rpm | 14 |
| MSP2_INAV_OSD_PREFERENCES.leftSidebarScroll  | nothing, not even image.analysis | 0 | nothing, not even OSD_PARAM_SHOW_CONFIG.osd_screen | 14 |
| MSP2_SET_BLACKBOX_CONFIG.blackboxDevice  | nothing, not even remarks.keywords | 0 | nothing, not even DEVICE_OP_WRITE.busname | 14 |
| MSP2_SET_BLACKBOX_CONFIG.blackboxRateNum  | nothing, not even event.qos | 0 | nothing, not even ADAP_TUNING.desired deg/s | 14 |
| MSP2_INAV_LOGIC_CONDITIONS_STATUS.conditionValues  | nothing, not even polyline.closed | 0 | nothing, not even MISSION_ITEM_INT.current | 14 |
| MSP2_INAV_PROGRAMMING_PID.gainI  | nothing, not even remarks.to | 0 | nothing, not even OPTICAL_FLOW_RAD.integration_time_us us | 14 |
| MSP2_INAV_SET_PROGRAMMING_PID.gainI  | nothing, not even remarks.to | 0 | nothing, not even OPTICAL_FLOW_RAD.integration_time_us us | 14 |
| MSP2_INAV_SAFEHOME.safehomeIndex  | nothing, not even contact.hostname | 0 | nothing, not even FENCE_FETCH_POINT.idx | 14 |
| MSP2_INAV_SET_SAFEHOME.safehomeIndex  | nothing, not even contact.hostname | 0 | nothing, not even FENCE_FETCH_POINT.idx | 14 |
| MSP2_INAV_SELECT_MIXER_PROFILE.mixerProfileIndex  | nothing, not even dxf.level | 0 | nothing, not even PARAM_VALUE.param_index | 14 |
| MSP2_INAV_QUERY_OUTPUT_ASSIGNMENT.outputMode  | nothing, not even event.qos | 0 | nothing, not even LOWEHEISER_GOV_EFI.throttle % | 14 |
| MSP2_INAV_CUSTOM_OSD_ELEMENT.visibilityValue  | nothing, not even link.uid | 3 | nothing, not even EVENT.id | 10 |
| MSP2_INAV_SET_CUSTOM_OSD_ELEMENTS.visibilityValue  | nothing, not even link.uid | 3 | nothing, not even EVENT.id | 10 |
| MSP_ADJUSTMENT_RANGES.auxSwitchChannelIndex  | nothing, not even contact.modulation | 2 | nothing, not even RC_CHANNELS_OVERRIDE_V2.active_mask | 11 |
| MSP_SENSOR_STATUS.pitotStatus Enum | nothing, not even sensor.elevation | 2 | nothing, not even BATTERY_STATUS_V2.status_flags | 11 |
| MSP2_INAV_FWUPDT_EXEC.updateType  | nothing, not even link.mime | 2 | nothing, not even UTM_GLOBAL_POSITION.update_rate cs | 11 |
| MSP2_INAV_GPS_UBLOX_COMMAND.ubxCommand  | nothing, not even image.reason | 2 | nothing, not even V2_EXTENSION.message_type | 11 |
| MSP_ADVANCED_CONFIG.useUnsyncedPwm  | nothing, not even event.uid | 0 | nothing, not even SENS_MPPT.mppt1_pwm us | 13 |
| MSP2_INAV_OSD_PREFERENCES.rightSidebarScroll  | nothing, not even link.remarks | 0 | nothing, not even OSD_PARAM_CONFIG.osd_screen | 13 |
| MSP_INAV_PID.headingHoldLpfFreq Hz | nothing, not even point.le | 6 | nothing, not even TARGET_ABSOLUTE.position_std m | 6 |
| MSP_SET_RX_CONFIG.maxCheck PWM | nothing, not even image.analysis | 0 | nothing, not even PARAM_MAP_RC.param_value_max | 12 |
| MSP_MISC.minCommand PWM | nothing, not even ellipse.minor | 0 | nothing, not even COMPASSMOT_STATUS.CompensationX | 12 |
| MSP2_INAV_OUTPUT_MAPPING.usageFlags  | nothing, not even event.time | 2 | nothing, not even SERIAL_CONTROL.flags | 10 |
| MSP2_INAV_OUTPUT_MAPPING_EXT.usageFlags  | nothing, not even event.time | 2 | nothing, not even SERIAL_CONTROL.flags | 10 |
| MSP2_INAV_OSD_PREFERENCES.units  | nothing, not even image.resolution | 2 | nothing, not even FUEL_STATUS.fuel_type | 10 |
| MSP_RTH_AND_LAND_CONFIG.rthAbortThreshold cm | nothing, not even vertex.hae | 0 | nothing, not even RALLY_POINT.break_alt m | 11 |
| MSP_RX_CONFIG.maxCheck PWM | nothing, not even event.qos | 0 | nothing, not even RC_CHANNELS_OVERRIDE.chan10_raw us | 11 |
| MSP_RX_CONFIG.minCheck PWM | nothing, not even event.qos | 0 | nothing, not even RC_CHANNELS_OVERRIDE.chan10_raw us | 11 |
| MSP_SET_RX_CONFIG.minCheck PWM | nothing, not even image.georegistered | 0 | nothing, not even PARAM_MAP_RC.param_value_min | 11 |
| MSP_SET_FAILSAFE_CONFIG.failsafeStickThreshold PWM units | nothing, not even event.stale | 0 | nothing, not even HIGH_LATENCY.failsafe | 11 |
| MSP_BLACKBOX_CONFIG.blackboxDevice  | nothing, not even image.analysis | 0 | nothing, not even FOLLOW_TARGET.rates | 11 |
| MSP_OSD_CONFIG.distAlarm meters | nothing, not even sensor.range | 0 | nothing, not even OSD_PARAM_SHOW_CONFIG_REPLY.min_value | 11 |
| MSP_SET_VTX_CONFIG.powerCount  | nothing, not even polyline.closed | 0 | nothing, not even SENS_POWER_BOARD.pwr_brd_digital_volt V | 11 |
| MSP2_SENSOR_GPS.year  | nothing, not even event.time | 0 | nothing, not even COMPONENT_INFORMATION_BASIC.time_manufacture_s s | 11 |
| MSP2_SENSOR_COMPASS.magX mGauss | nothing, not even sensor.fov | 0 | nothing, not even PID_TUNING.FF | 11 |
| MSP2_INAV_STATUS.mixerProfile Index | nothing, not even contact.freq | 0 | nothing, not even STORM32_GIMBAL_MANAGER_STATUS.profile | 11 |
| MSP2_INAV_SET_MISC.minCommand PWM | nothing, not even sensor.range | 0 | nothing, not even PARAM_MAP_RC.param_value_min | 11 |
| MSP2_INAV_OSD_SET_PREFERENCES.videoSystem  | nothing, not even image.mimecsv | 0 | nothing, not even HIL_CONTROLS.mode | 11 |
| MSP_SIMULATOR.osdStartY  | nothing, not even image.bands | 0 | nothing, not even LOGGING_DATA.first_message_offset bytes | 11 |
| MSP2_PID.D  | nothing, not even spin.yaw | 0 | nothing, not even ADAP_TUNING.f_dot | 11 |
| MSP2_INAV_SET_SAFEHOME.enabled  | nothing, not even image.analysis | 0 | nothing, not even HIGH_LATENCY.failsafe | 11 |
| MSP2_INAV_RATE_DYNAMICS.correctionEnd % | nothing, not even point.ce | 0 | nothing, not even MAG_CAL_REPORT.scale_factor | 11 |
| MSP2_INAV_RATE_DYNAMICS.weightCenter % | nothing, not even attitude.eYaw | 0 | nothing, not even AHRS.accel_weight | 11 |
| MSP2_INAV_SET_RATE_DYNAMICS.weightCenter % | nothing, not even ellipse.angle | 0 | nothing, not even HIGH_LATENCY2.target_heading deg/2 | 11 |
| MSP2_INAV_SET_RATE_DYNAMICS.weightEnd % | nothing, not even request.notify | 0 | nothing, not even AHRS.accel_weight | 11 |
| MSP_OSD_CHAR_WRITE.address  | nothing, not even event.how | 2 | nothing, not even CAMERA_FEEDBACK.img_idx | 10 |
| MSP_SET_FILTER_CONFIG.legacyGyroStage2LpfHz  | nothing, not even image.size | 2 | nothing, not even LINK_NODE_STATUS.rx_parse_err bytes | 10 |
| MSP2_INAV_TIMER_OUTPUT_MODE.timerIndex  | nothing, not even event.time | 2 | nothing, not even NAV_FILTER_BIAS.usec | 10 |
| MSP2_INAV_SERVO_MIXER.p2InputSource  | nothing, not even image.mime | 2 | nothing, not even STORM32_GIMBAL_MANAGER_STATUS.profile | 10 |
| MSP_SET_RTH_AND_LAND_CONFIG.rthClimbIgnoreEmerg Boolean | nothing, not even polyline.closed | 0 | nothing, not even GIMBAL_MANAGER_SET_MANUAL_CONTROL.flags | 11 |
| MSP_SET_RTH_AND_LAND_CONFIG.minRthDistance cm | nothing, not even sensor.range | 2 | nothing, not even OBSTACLE_DISTANCE_3D.min_distance m | 9 |
| MSP_SET_OSD_CONFIG.videoSystem Enum | nothing, not even image.type | 2 | nothing, not even VIDEO_STREAM_INFORMATION.uri | 9 |
| MSP_SET_3D.neutral PWM | nothing, not even sensor.north | 2 | nothing, not even SET_ACTUATOR_CONTROL_TARGET.controls | 9 |
| MSP2_INAV_SET_MC_BRAKING.brakingBankAngle degrees | nothing, not even sensor.north | 2 | nothing, not even TRAJECTORY_REPRESENTATION_WAYPOINTS.pos_yaw rad | 9 |
| MSP2_INAV_LOGIC_CONDITIONS.activatorId  | nothing, not even link.uid | 2 | nothing, not even FIRES.effector_id | 9 |
| MSP2_INAV_SET_LOGIC_CONDITIONS.activatorId  | nothing, not even link.uid | 2 | nothing, not even FIRES.effector_id | 9 |
| MSP_VTXTABLE_POWERLEVEL.label  | nothing, not even event.how | 1 | nothing, not even OPEN_DRONE_ID_SELF_ID.description | 10 |
| MSP_VTX_CONFIG.lowPowerDisarm Enum | nothing, not even dxf.level | 0 | nothing, not even SMART_BATTERY_INFO.discharge_minimum_voltage mV | 10 |
| MSP2_INAV_OSD_SET_ALARMS.currentAlarm A | nothing, not even request.authority | 0 | nothing, not even FLIGHT_INFORMATION.arming_time_utc us | 10 |
| MSP2_INAV_LOGIC_CONDITIONS.operation  | nothing, not even link.relation | 0 | nothing, not even UTM_GLOBAL_POSITION.flags | 10 |
| MSP2_INAV_SET_MC_BRAKING.brakingBoostDisengageSpeed cm/s | nothing, not even track.speed | 2 | nothing, not even VFR_HUD.throttle % | 8 |
| MSP_SET_INAV_PID.headingHoldLpfFreq Hz | nothing, not even point.le | 4 | nothing, not even RESPONSE_EVENT_ERROR.reason | 6 |
| MSP_SET_MODE_RANGE.auxChannelIndex Index | nothing, not even contact.modulation | 2 | nothing, not even ENCAPSULATED_DATA.seqnr | 9 |
| MSP2_INAV_SET_MC_BRAKING.brakingDisengageSpeed cm/s | nothing, not even track.speed | 4 | nothing, not even VFR_HUD.throttle % | 6 |
| MSP2_INAV_MIXER.hasFlaps  | nothing, not even image.analysis | 6 | nothing, not even MISSION_ITEM_INT.current | 4 |
| MSP2_INAV_SERVO_MIXER.inputSource  | nothing, not even remarks.source | 2 | nothing, not even ESAD_STATE.input_1 | 9 |
| MSP2_INAV_SET_SERVO_MIXER.inputSource  | nothing, not even remarks.source | 2 | nothing, not even ESAD_STATE.input_1 | 9 |
| MSP2_INAV_QUERY_OUTPUT_ASSIGNMENT.timerCount  | nothing, not even remarks.time | 2 | nothing, not even GENERATOR_STATUS.runtime s | 9 |
| MSP2_INAV_OUTPUT_MAPPING_EXT.timerId  | nothing, not even link.uid | 2 | nothing, not even UAVCAN_NODE_INFO.hw_unique_id | 8 |
| MSP2_INAV_GVAR_STATUS.gvarValues  | nothing, not even image.bands | 0 | nothing, not even MEMORY_VECT.value | 10 |
| MSP2_INAV_DRONECAN_ASYNC_REQUEST.service_id  | nothing, not even request.notify | 3 | nothing, not even COMMAND_LONG.command | 6 |
| MSP2_INAV_OSD_PREFERENCES.videoSystem  | nothing, not even image.type | 1 | nothing, not even HERELINK_VIDEO_STREAM_INFORMATION.uri | 8 |
| MSP_SET_INAV_PID.headingHoldRateLimit deg/s | nothing, not even spin.roll | 0 | nothing, not even RADIO_CALIBRATION.gyro | 9 |
| MSP_SET_RTH_AND_LAND_CONFIG.landMinAltVspd cm/s | nothing, not even image.mimecsv | 0 | nothing, not even HIL_CONTROLS.nav_mode | 9 |
| MSP_SET_ADJUSTMENT_RANGE.auxSwitchChannelIndex  | nothing, not even contact.modulation | 0 | nothing, not even DIGICAM_CONFIGURE.mode | 9 |
| MSP_SET_RC_DEADBAND.altHoldDeadband PWM | nothing, not even event.stale | 0 | nothing, not even ASLCTRL_DATA.aslctrl_mode | 9 |
| MSP_SIMULATOR.osdHeader  | nothing, not even image.mime | 0 | nothing, not even OPEN_DRONE_ID_MESSAGE_PACK.single_message_size bytes | 9 |
| MSP_MODE_RANGES.auxChannelIndex Index | nothing, not even contact.modulation | 2 | nothing, not even PARAM_MAP_RC.parameter_rc_channel_index | 7 |
| MSP_SET_MIXER.mixerMode  | nothing, not even contact.modulation | 2 | nothing, not even SET_MODE.target_system | 7 |
| MSP2_INAV_OUTPUT_ASSIGNMENT.functionIndex Index | nothing, not even sensor.model | 2 | nothing, not even RESPONSE_EVENT_ERROR.sequence | 7 |
| MSP2_INAV_QUERY_OUTPUT_ASSIGNMENT.functionIndex Index | nothing, not even sensor.model | 2 | nothing, not even RESPONSE_EVENT_ERROR.sequence | 7 |
| MSP_SET_RTH_AND_LAND_CONFIG.landMaxAltVspd cm/s | nothing, not even image.georegistered | 0 | nothing, not even GPS_INPUT.vdop | 8 |
| MSP_SET_RTH_AND_LAND_CONFIG.emergDescentRate cm/s | nothing, not even spin.pitch | 0 | nothing, not even TARGET_HANDOVER.vz m/s | 8 |
| MSP_SET_RX_CONFIG.spektrumSatBind Count/Flag | nothing, not even event.opex | 0 | nothing, not even UAVIONIX_ADSB_OUT_CONTROL.x_bit | 8 |
| MSP_SET_ADJUSTMENT_RANGE.adjustmentIndex  | nothing, not even image.bands | 0 | nothing, not even MISSION_WRITE_PARTIAL_LIST.start_index | 8 |
| MSP_SET_SERVO_MIX_RULE.inputSource Enum | nothing, not even image.mime | 0 | nothing, not even ESAD_STATE.input_1 | 8 |
| MSP2_SENSOR_GPS.day  | nothing, not even event.start | 0 | nothing, not even GPS_INPUT.time_week | 8 |
| MSP2_INAV_SET_PROGRAMMING_PID.enabled  | nothing, not even image.analysis | 0 | nothing, not even MISSION_ITEM_INT.current | 8 |
| MSP2_INAV_PROGRAMMING_PID_STATUS.pidOutputs  | nothing, not even image.fov | 0 | nothing, not even ACTUATOR_OUTPUT_STATUS.actuator | 8 |
| MSP2_INAV_RATE_DYNAMICS.weightEnd % | nothing, not even event.stale | 0 | nothing, not even AHRS.accel_weight | 8 |
| MSP_VTX_CONFIG.vtxTableAvailable  | nothing, not even image.analysis | 2 | nothing, not even MOUNT_CONFIGURE.stab_yaw | 6 |
| MSP_SET_PID_ADVANCED.legacyRollPitchItermIgnore  | nothing, not even image.analysis | 2 | nothing, not even COMMAND_INT.current | 6 |
| MSP_SET_PID_ADVANCED.legacyYawItermIgnore  | nothing, not even image.analysis | 2 | nothing, not even COMMAND_INT.current | 6 |
| MSP_SET_PID_ADVANCED.legacyYawPLimit  | nothing, not even image.analysis | 2 | nothing, not even COMMAND_INT.current | 6 |
| MSP_SET_PID_ADVANCED.legacyPidSumLimit  | nothing, not even image.analysis | 2 | nothing, not even COMMAND_INT.current | 6 |
| MSP2_INAV_SET_SERVO_MIXER.conditionId  | nothing, not even image.analysis | 2 | nothing, not even MISSION_ITEM_INT.current | 6 |
| MSP2_INAV_GEOZONE.type  | nothing, not even event.type | 2 | nothing, not even TARGET_SET_COORD.time_end us | 6 |
| MSP2_INAV_SET_GEOZONE.type  | nothing, not even event.type | 2 | nothing, not even TARGET_SET_COORD.time_end us | 6 |
| MSP_SET_FILTER_CONFIG.bfCompatDtermNotchHz  | nothing, not even image.size | 2 | nothing, not even LINK_NODE_STATUS.rx_parse_err bytes | 7 |
| MSP_SET_FILTER_CONFIG.bfCompatDtermNotchCutoff  | nothing, not even image.size | 2 | nothing, not even LINK_NODE_STATUS.rx_parse_err bytes | 7 |
| MSP_SET_RTH_AND_LAND_CONFIG.rthAbortThreshold cm | nothing, not even event.qos | 2 | nothing, not even HIL_CONTROLS.throttle | 6 |
| MSP_SET_FILTER_CONFIG.bfCompatGyroNotch2Hz  | nothing, not even image.analysis | 2 | nothing, not even SECURE_COMMAND.sig_length | 6 |
| MSP_SET_FILTER_CONFIG.bfCompatGyroNotch2Cutoff  | nothing, not even image.analysis | 2 | nothing, not even SECURE_COMMAND.sig_length | 6 |
| MSP2_INAV_SET_RATE_PROFILE.manualRcYawExpo  | nothing, not even attitude.yaw | 2 | nothing, not even RC_CHANNELS.chan8_raw us | 6 |
| MSP2_INAV_SET_MC_BRAKING.brakingTimeout ms | nothing, not even event.stale | 2 | nothing, not even TRAJECTORY_REPRESENTATION_BEZIER.delta s | 6 |
| MSP2_INAV_MIXER.appliedMixerPreset  | nothing, not even image.mime | 2 | nothing, not even OSD_PARAM_CONFIG.config_type | 6 |
| MSP2_INAV_EZ_TUNE_SET.snappiness  | nothing, not even request.priority | 3 | nothing, not even GIMBAL_MANAGER_SET_PITCHYAW.flags | 4 |
| MSP_RX_CONFIG.reserved1  | nothing, not even remarks.source | 0 | nothing, not even FOLLOW_TARGET.attitude_q | 7 |
| MSP_RX_CONFIG.reserved2  | nothing, not even remarks.source | 0 | nothing, not even FOLLOW_TARGET.attitude_q | 7 |
| MSP_RX_CONFIG.reserved3  | nothing, not even remarks.source | 0 | nothing, not even FOLLOW_TARGET.attitude_q | 7 |
| MSP_OSD_CONFIG.videoSystem Enum | nothing, not even image.mime | 0 | nothing, not even HIL_CONTROLS.mode | 7 |
| MSP_OSD_CONFIG.units Enum | nothing, not even image.resolution | 0 | nothing, not even OSD_PARAM_CONFIG.osd_index | 7 |
| MSP_SET_FILTER_CONFIG.dtermLpfHz Hz | nothing, not even contact.freq | 0 | nothing, not even PID_TUNING.PDmod | 7 |
| MSP_SERVO_MIX_RULES.inputSource Enum | nothing, not even contact.modulation | 0 | nothing, not even ESAD_STATE.input_1 | 7 |
| MSP2_INAV_OSD_ALARMS.gForceAxisMaxAlarm G * 1000 | nothing, not even ellipse.major | 0 | nothing, not even VIBRATION.vibration_x | 7 |
| MSP2_INAV_OSD_SET_ALARMS.gForceAxisMinAlarm G * 1000 | nothing, not even event.opex | 0 | nothing, not even OSD_PARAM_SHOW_CONFIG_REPLY.min_value | 7 |
| MSP2_INAV_OSD_SET_PREFERENCES.rightSidebarScroll  | nothing, not even ellipse.angle | 0 | nothing, not even OSD_PARAM_SHOW_CONFIG.osd_screen | 7 |
| MSP2_SET_BLACKBOX_CONFIG.blackboxRateDenom  | nothing, not even event.qos | 0 | nothing, not even ADAP_TUNING.desired deg/s | 7 |
| MSP2_INAV_SET_LOGIC_CONDITIONS.operation  | nothing, not even link.relation | 0 | nothing, not even MISSION_ITEM_INT.current | 7 |
| MSP2_INAV_LOGIC_CONDITIONS_SINGLE.operation  | nothing, not even link.relation | 0 | nothing, not even MISSION_ITEM_INT.current | 7 |
| MSP_SET_RTH_AND_LAND_CONFIG.rthTailFirst Boolean | nothing, not even polyline.closed | 1 | nothing, not even RALLY_POINT.flags | 6 |
| MSP_SET_RTH_AND_LAND_CONFIG.landSlowdownMinAlt cm | nothing, not even track.speed | 0 | nothing, not even GPS2_RAW.vel cm/s | 7 |
| MSP_FAILSAFE_CONFIG.failsafeStickThreshold PWM units | nothing, not even event.stale | 0 | nothing, not even REXROTH_MOTION_PLATFORM.error_code | 7 |
| MSP_SET_VTX_CONFIG.frequency  | nothing, not even remarks.source | 0 | nothing, not even DEVICE_OP_READ.regstart | 7 |
| MSP_FILTER_CONFIG.dtermLpfHz Hz | nothing, not even attitude.ePitch | 0 | nothing, not even PID_TUNING.PDmod | 7 |
| MSP_SET_PID_ADVANCED.bfCompatDeltaMethod  | nothing, not even image.analysis | 0 | nothing, not even COMMAND_INT.current | 7 |
| MSP_SET_PID_ADVANCED.bfCompatVbatPidComp  | nothing, not even image.analysis | 0 | nothing, not even COMMAND_INT.current | 7 |
| MSP_SET_PID_ADVANCED.bfCompatSetpointRelaxRatio  | nothing, not even image.analysis | 0 | nothing, not even COMMAND_INT.current | 7 |
| MSP_SET_PID_ADVANCED.bfCompatItermThrottleGain  | nothing, not even image.analysis | 0 | nothing, not even COMMAND_INT.current | 7 |
| MSP_RC_TUNING.legacyRcRate  | nothing, not even event.stale | 0 | nothing, not even UAVCAN_NODE_STATUS.sub_mode | 7 |
| MSP_RC_TUNING.rcExpo  | nothing, not even sensor.roll | 0 | nothing, not even ATTITUDE_TARGET.body_roll_rate rad/s | 7 |
| MSP_SERVO_CONFIGURATIONS.legacyForwardChan  | nothing, not even image.type | 0 | nothing, not even MLRS_RADIO_LINK_FLOW_CONTROL.txbuf c% | 7 |
| MSP_3D.deadbandLow PWM | nothing, not even image.fov | 0 | nothing, not even SET_ATTITUDE_TARGET.thrust_body | 7 |
| MSP_3D.deadbandHigh PWM | nothing, not even image.fov | 0 | nothing, not even VELOCITY_LIMITS.yaw_rate_limit rad/s | 7 |
| MSP2_COMMON_SET_TZ.tz_automatic_dst bool | nothing, not even image.analysis | 0 | nothing, not even CELLULAR_CONFIG.enable_lte | 7 |
| MSP2_INAV_SET_MC_BRAKING.brakingBoostFactor % | nothing, not even track.speed | 0 | nothing, not even VFR_HUD.throttle % | 7 |
| MSP2_INAV_OSD_ALARMS.gForceAxisMinAlarm G * 1000 | nothing, not even ellipse.minor | 0 | nothing, not even VIBRATION.vibration_x | 7 |
| MSP2_INAV_OSD_SET_ALARMS.altAlarm meters | nothing, not even request.wilcoby | 0 | nothing, not even FLIGHT_INFORMATION.arming_time_utc us | 7 |
| MSP2_INAV_OSD_SET_ALARMS.gForceAxisMaxAlarm G * 1000 | nothing, not even event.opex | 0 | nothing, not even OSD_PARAM_SHOW_CONFIG_REPLY.max_value | 7 |
| MSP2_INAV_OSD_SET_PREFERENCES.leftSidebarScroll  | nothing, not even image.width | 0 | nothing, not even OSD_PARAM_CONFIG.osd_screen | 7 |
| MSP_SIMULATOR.osdStartX  | nothing, not even image.bands | 0 | nothing, not even LOGGING_DATA_ACKED.first_message_offset bytes | 7 |
| MSP2_INAV_SERVO_MIXER.conditionId  | nothing, not even link.relation | 0 | nothing, not even MISSION_ITEM_INT.current | 7 |
| MSP2_INAV_SET_RATE_DYNAMICS.sensitivityEnd % | nothing, not even sensor.range | 0 | nothing, not even HIGH_LATENCY2.target_heading deg/2 | 7 |
| MSP_SET_INAV_PID.legacyAsyncProcessing  | nothing, not even link.remarks | 0 | nothing, not even COMMAND_INT.current | 6 |
| MSP_SET_INAV_PID.legacyAsyncValue1  | nothing, not even link.remarks | 0 | nothing, not even COMMAND_INT.current | 6 |
| MSP_SET_INAV_PID.legacyAsyncValue2  | nothing, not even link.remarks | 0 | nothing, not even COMMAND_INT.current | 6 |
| MSP_SET_INAV_PID.legacyYawJumpLimit  | nothing, not even link.remarks | 0 | nothing, not even COMMAND_INT.current | 6 |
| MSP_VTX_CONFIG.power  | nothing, not even dxf.level | 0 | nothing, not even RANGEFINDER.voltage V | 6 |
| MSP_ADVANCED_CONFIG.gyroSyncDenom  | nothing, not even link.relation | 0 | nothing, not even MISSION_ITEM_INT.current | 6 |
| MSP_ADVANCED_CONFIG.pidProcessDenom  | nothing, not even link.relation | 0 | nothing, not even MISSION_ITEM_INT.current | 6 |
| MSP_FILTER_CONFIG.bfCompatDtermNotchCutoff  | nothing, not even link.relation | 0 | nothing, not even MISSION_ITEM_INT.current | 6 |
| MSP_FILTER_CONFIG.bfCompatGyroNotch2Cutoff  | nothing, not even link.relation | 0 | nothing, not even MISSION_ITEM_INT.current | 6 |
| MSP_SENSOR_ALIGNMENT.gyroAlign  | nothing, not even attitude.roll | 0 | nothing, not even FOLLOW_TARGET.rates | 6 |
| MSP_SENSOR_ALIGNMENT.accAlign  | nothing, not even attitude.roll | 0 | nothing, not even FOLLOW_TARGET.rates | 6 |
| MSP_GPSSVINFO.protocolVersion  | nothing, not even event.stale | 0 | nothing, not even MISSION_ITEM_INT.current | 6 |
| MSP_SET_3D.deadbandLow PWM | nothing, not even track.slope | 0 | nothing, not even HIL_CONTROLS.throttle | 6 |
| MSP_SET_3D.deadbandHigh PWM | nothing, not even spin.roll | 0 | nothing, not even VFR_HUD.throttle % | 6 |
| MSP2_COMMON_SETTING_INFO.section  | nothing, not even dxf.level | 0 | nothing, not even STORM32_GIMBAL_MANAGER_STATUS.profile | 6 |
| MSP2_COMMON_PG_LIST.pgn  | nothing, not even event.uid | 0 | nothing, not even CAN_FILTER_MODIFY.ids | 6 |
| MSP2_SENSOR_GPS.month  | nothing, not even event.start | 0 | nothing, not even SENS_POWER_BOARD.timestamp us | 6 |
| MSP2_INAV_MC_BRAKING.brakingBoostFactor % | nothing, not even track.speed | 0 | nothing, not even SET_ATTITUDE_TARGET.thrust | 6 |
| MSP2_INAV_SET_MC_BRAKING.brakingBoostTimeout ms | nothing, not even event.stale | 0 | nothing, not even COMMAND_LONG_STAMPED.vehicle_timestamp | 6 |
| MSP2_INAV_SET_MIXER.motorStopOnLow  | nothing, not even contact.modulation | 0 | nothing, not even COMPASSMOT_STATUS.CompensationX | 6 |
| MSP2_INAV_OSD_SET_ALARMS.distAlarm meters | nothing, not even request.wilcoby | 0 | nothing, not even OSD_PARAM_SHOW_CONFIG_REPLY.increment | 6 |
| MSP2_INAV_OSD_SET_ALARMS.negAltAlarm meters | nothing, not even request.wilcoby | 0 | nothing, not even RANGING_BEACON.alt_type | 6 |
| MSP2_INAV_OSD_PREFERENCES.crosshairsStyle  | nothing, not even image.type | 0 | nothing, not even VIDEO_STREAM_INFORMATION.hfov deg | 6 |
| MSP2_INAV_OSD_SET_PREFERENCES.sidebarScrollArrows  | nothing, not even sensor.north | 0 | nothing, not even OSD_PARAM_CONFIG.osd_screen | 6 |
| MSP2_INAV_OSD_SET_PREFERENCES.statsEnergyUnit  | nothing, not even event.opex | 0 | nothing, not even FUEL_STATUS.fuel_type | 6 |
| MSP2_INAV_SET_TEMP_SENSOR_CONFIG.label  | nothing, not even sensor.model | 0 | nothing, not even AIRSPEED.id | 6 |
| MSP_SIMULATOR.accX  | nothing, not even image.resolution | 2 | nothing, not even MAG_CAL_REPORT.fitness mgauss | 4 |
| MSP_SIMULATOR.accY  | nothing, not even image.resolution | 2 | nothing, not even MAG_CAL_REPORT.fitness mgauss | 4 |
| MSP_SIMULATOR.accZ  | nothing, not even image.resolution | 2 | nothing, not even MAG_CAL_REPORT.fitness mgauss | 4 |
| MSP2_INAV_PROGRAMMING_PID.gainP  | nothing, not even image.resolution | 0 | nothing, not even PID_TUNING.SRate | 6 |
| MSP2_INAV_SET_PROGRAMMING_PID.gainP  | nothing, not even image.resolution | 0 | nothing, not even PID_TUNING.SRate | 6 |
| MSP2_PID.P  | nothing, not even image.resolution | 0 | nothing, not even PID_TUNING.PDmod | 6 |
| MSP2_SET_PID.P  | nothing, not even attitude.ePitch | 0 | nothing, not even PID_TUNING.PDmod | 6 |
| MSP2_SET_PID.FF  | nothing, not even contact.modulation | 0 | nothing, not even CUBEPILOT_FIRMWARE_UPDATE_RESP.offset bytes | 6 |
| MSP2_INAV_FW_APPROACH.approachIndex  | nothing, not even request.priority | 0 | nothing, not even PARAM_VALUE.param_index | 6 |
| MSP2_INAV_SET_FW_APPROACH.approachIndex Index | nothing, not even request.priority | 0 | nothing, not even PARAM_VALUE.param_index | 6 |
| MSP2_INAV_RATE_DYNAMICS.sensitivityCenter % | nothing, not even sensor.roll | 0 | nothing, not even REXROTH_MOTION_PLATFORM.actuator5 m | 6 |
| MSP2_INAV_RATE_DYNAMICS.sensitivityEnd % | nothing, not even point.le | 0 | nothing, not even SENS_POWER_BOARD.pwr_brd_ext_amp A | 6 |
| MSP2_INAV_SET_RATE_DYNAMICS.correctionEnd % | nothing, not even point.ce | 0 | nothing, not even GNSS_INTEGRITY.corrections_quality | 6 |
| MSP2_INAV_EZ_TUNE.stability  | nothing, not even event.stale | 0 | nothing, not even LOCAL_POSITION_NED_COV.z m | 6 |
| MSP2_INAV_EZ_TUNE.snappiness  | nothing, not even request.priority | 0 | nothing, not even LOCAL_POSITION_NED_COV.az m/s/s | 6 |
| MSP2_INAV_EZ_TUNE_SET.stability  | nothing, not even dxf.level | 0 | nothing, not even MAG_CAL_REPORT.orientation_confidence | 6 |
| MSP2_INAV_CUSTOM_OSD_ELEMENT.visibilityType  | nothing, not even image.analysis | 0 | nothing, not even CAMERA_FOV_STATUS.vfov deg | 6 |
| MSP2_INAV_SET_CUSTOM_OSD_ELEMENTS.visibilityType  | nothing, not even image.analysis | 0 | nothing, not even CAMERA_FOV_STATUS.vfov deg | 6 |
| MSP2_INAV_OUTPUT_ASSIGNMENT.usageType  | nothing, not even link.uid | 0 | nothing, not even SERIAL_CONTROL.flags | 6 |
| MSP2_INAV_QUERY_OUTPUT_ASSIGNMENT.usageType  | nothing, not even link.uid | 0 | nothing, not even SERIAL_CONTROL.flags | 6 |
| MSP2_INAV_SET_GVAR.value  | nothing, not even event.stale | 0 | nothing, not even PARAM_MAP_RC.param_value_min | 6 |
| MSP_SENSOR_CONFIG.pitotHardware  | nothing, not even sensor.type | 3 | nothing, not even DISTANCE_SENSOR.type | 2 |
| MSP2_INAV_EZ_TUNE_SET.aggressiveness  | nothing, not even dxf.level | 2 | nothing, not even MAG_CAL_REPORT.orientation_confidence | 3 |
| MSP_MIXER.mixerMode  | nothing, not even image.mimecsv | 0 | nothing, not even SIM_STATE.q2 | 4 |
| MSP2_INAV_EZ_TUNE.aggressiveness  | nothing, not even attitude.pitch | 0 | nothing, not even SENSOR_AIRFLOW_ANGLES.angleofattack deg | 4 |
| MSP2_INAV_EZ_TUNE_SET.damping  | nothing, not even track.speed | 0 | nothing, not even PID_TUNING.PDmod | 4 |
| MSP_FILTER_CONFIG.legacyGyroNotchCutoff  | nothing, not even contact.callsign | 0 | nothing, not even MISSION_ITEM_INT.current | 3 |
| MSP2_SENSOR_GPS.sec  | nothing, not even spin.yaw | 0 | nothing, not even SENS_POWER_BOARD.timestamp us | 3 |
| MSP2_INAV_SET_MIXER.appliedMixerPreset  | nothing, not even contact.modulation | 0 | nothing, not even STORM32_GIMBAL_MANAGER_STATUS.profile | 3 |
| MSP2_PID.FF  | nothing, not even image.fov | 0 | nothing, not even HIL_CONTROLS.yaw_rudder | 3 |
| MSP_RX_CONFIG.bfCompatRcInterpolation  | nothing, not even remarks.source | 0 | nothing, not even CUBEPILOT_FIRMWARE_UPDATE_RESP.offset bytes | 3 |
| MSP_RX_CONFIG.bfCompatRcInterpolationInt  | nothing, not even remarks.source | 0 | nothing, not even CUBEPILOT_FIRMWARE_UPDATE_RESP.offset bytes | 3 |
| MSP_RX_CONFIG.bfCompatAirModeThreshold  | nothing, not even remarks.source | 0 | nothing, not even CUBEPILOT_FIRMWARE_UPDATE_RESP.offset bytes | 3 |
| MSP_RX_CONFIG.bfCompatFpvCamAngle  | nothing, not even remarks.source | 0 | nothing, not even CUBEPILOT_FIRMWARE_UPDATE_RESP.offset bytes | 3 |
| MSP_ADJUSTMENT_RANGES.adjustmentFunction  | nothing, not even image.quality | 0 | nothing, not even PARAM_EXT_VALUE.param_value | 3 |
| MSP_DISPLAYPORT.subCommand  | nothing, not even image.resolution | 0 | nothing, not even DEVICE_OP_WRITE.busname | 3 |
| MSP2_INAV_OSD_SET_ALARMS.gForceAlarm G * 1000 | nothing, not even event.opex | 0 | nothing, not even FLIGHT_INFORMATION.arming_time_utc us | 3 |
| MSP2_INAV_OSD_PREFERENCES.sidebarScrollArrows  | nothing, not even image.north | 0 | nothing, not even SENSOR_AIRFLOW_ANGLES.sideslip deg | 3 |
| MSP2_INAV_EZ_TUNE_SET.expo  | nothing, not even event.opex | 0 | nothing, not even REXROTH_MOTION_PLATFORM.effect_setpoint_x m | 3 |
| MSP2_INAV_SET_MIXER.hasFlaps  | nothing, not even event.access | 0 | nothing, not even STORM32_GIMBAL_MANAGER_STATUS.manager_flags | 2 |
| MSP2_INAV_OSD_ALARMS.gForceAlarm G * 1000 | nothing, not even vertex.hae | 0 | nothing, not even VFR_HUD.throttle % | 2 |
| MSP2_INAV_OSD_SET_PREFERENCES.crosshairsStyle  | nothing, not even sensor.north | 0 | nothing, not even OSD_PARAM_CONFIG.osd_screen | 2 |
| MSP2_INAV_PROGRAMMING_PID.gainFF  | nothing, not even contact.modulation | 0 | nothing, not even ADAP_TUNING.u | 2 |
| MSP2_INAV_SET_PROGRAMMING_PID.gainFF  | nothing, not even contact.modulation | 0 | nothing, not even ADAP_TUNING.u | 2 |
| MSP2_PID.I  | nothing, not even image.width | 0 | nothing, not even NAMED_VALUE_INT.value | 2 |
| MSP2_SET_PID.I  | nothing, not even event.uid | 0 | nothing, not even TARGET_BOX_COORD.target_set_id | 2 |
| MSP2_INAV_EZ_TUNE.expo  | nothing, not even event.opex | 0 | nothing, not even RAW_IMU.zacc | 2 |
| MSP_SET_SENSOR_CONFIG.pitotHardware  | nothing, not even sensor.elevation | 0 | nothing, not even HIGH_LATENCY2.autopilot | 2 |
| MSP_SERVO_MIX_RULES.legacyMax  | nothing, not even contact.callsign | 0 | nothing, not even BATTLE_DAMAGE_ASSESSMENT.destruction_pct % | 2 |
