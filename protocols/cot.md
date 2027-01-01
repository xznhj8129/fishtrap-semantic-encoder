# cot: what does it mean in mavlink and msp?

Made by a machine that never saw the names. **Nobody has checked it.**

*Sure* is how many of 100 wrong ones are further away. From 95 it says yes, and below 50 nothing like it.

| cot | mavlink | sure | msp | sure |
|---|---|---|---|---|
| vertex.lon  | GPS_RAW_INT.lon degE7 | 96 | MSP2_INAV_SET_SAFEHOME.longitude | 78 |
| vertex.lat  | GPS_RAW_INT.lat degE7 | 98 | MSP2_INAV_SET_SAFEHOME.latitude | 74 |
| attitude.yaw  | VICON_POSITION_ESTIMATE.yaw rad | 89 | MSP2_INAV_FULL_LOCAL_POSE.yaw deci-degrees | 80 |
| point.lat  | GPS_RAW_INT.lat degE7 | 100 | MSP2_INAV_SET_SAFEHOME.latitude | 68 |
| point.lon  | GPS_RAW_INT.lon degE7 | 98 | MSP2_INAV_SET_SAFEHOME.longitude | 69 |
| track.course  | OPEN_DRONE_ID_LOCATION.direction cdeg | 86 | MSP2_INAV_WIND.windAngle degrees | 55 |
| sensor.roll  | STORM32_GIMBAL_MANAGER_CORRECT_ROLL.roll rad | 69 | MSP_ATTITUDE.roll deci-degrees | 65 |
| image.size  | ENCAPSULATED_DATA.data | 78 | MSP2_INAV_FWUPDT_PREPARE.firmwareSize | 56 |
| attitude.pitch  | GIMBAL_MANAGER_SET_PITCHYAW.pitch rad | 65 | nothing, not even MSP_ATTITUDE.pitch deci-degrees | 49 |
| track.slope  | ADSB_VEHICLE.ver_velocity cm/s | 81 | nothing, not even MSP2_SENSOR_GPS.nedVelDown cm/s | 27 |
| ellipse.angle  | FIGURE_EIGHT_EXECUTION_STATUS.orientation rad | 90 | nothing, not even MSP2_INAV_FULL_LOCAL_POSE.yaw deci-degrees | 16 |
| track.eSpeed  | UTM_GLOBAL_POSITION.vel_acc cm/s | 89 | nothing, not even MSP2_SENSOR_GPS.hVelAccuracy cm/s | 13 |
| image.height  | DATA_TRANSMISSION_HANDSHAKE.height | 95 | nothing, not even MSP_SET_RAW_GPS.altitude m | 7 |
| attitude.eYaw  | RWS_POSE.accuracy_yaw rad | 79 | nothing, not even MSP2_COMMON_SET_MOTOR_MIXER.yawWeight Scaled (0-4000) | 21 |
| spin.eYaw  | RWS_POSE.accuracy_yaw rad | 79 | nothing, not even MSP2_COMMON_SET_MOTOR_MIXER.yawWeight Scaled (0-4000) | 21 |
| image.width  | DATA_TRANSMISSION_HANDSHAKE.width | 96 | nothing, not even MSP_LED_COLORS.value | 4 |
| image.bands  | nothing, not even ICAROUS_KINEMATIC_BANDS.numBands | 45 | MSP_VTX_CONFIG.channelCount | 52 |
| attitude.roll  | STORM32_GIMBAL_MANAGER_CORRECT_ROLL.roll rad | 58 | nothing, not even MSP_BOARD_ALIGNMENT.rollAlign deci-degrees | 32 |
| attitude.ePitch  | RWS_POSE.accuracy_pitch rad | 70 | nothing, not even MSP_SIMULATOR.attitudePitch | 15 |
| spin.ePitch  | RWS_POSE.accuracy_pitch rad | 70 | nothing, not even MSP_SIMULATOR.attitudePitch | 15 |
| event.uid  | EVENT.id | 55 | nothing, not even MSP_UID.uid2 | 26 |
| sensor.azimuth  | DISTANCE_SENSOR.orientation | 61 | nothing, not even MSP_CALIBRATION_DATA.magZeroZ Raw ADC | 18 |
| image.url  | TARGET_HANDOVER.match_media_url | 60 | nothing, not even MSP2_COMMON_SET_MSP_RC_LINK_STATS.validLink Boolean | 16 |
| image.resolution  | CAMERA_INFORMATION.resolution_v pix | 67 | nothing, not even MSP2_SENSOR_OPTIC_FLOW.quality | 9 |
| sensor.vfov  | DISTANCE_SENSOR.vertical_fov rad | 68 | nothing, not even MSP2_SENSOR_HEADTRACKER.sensitivity | 6 |
| sensor.fov  | DISTANCE_SENSOR.horizontal_fov rad | 65 | nothing, not even MSP2_SENSOR_HEADTRACKER.sensitivity | 6 |
| sensor.north  | DISTANCE_SENSOR.orientation | 59 | nothing, not even MSP_BOARD_ALIGNMENT.yawAlign deci-degrees | 10 |
| sensor.elevation  | DISTANCE_SENSOR.orientation | 54 | nothing, not even MSP_BOARD_ALIGNMENT.rollAlign deci-degrees | 14 |
| image.fov  | VIDEO_STREAM_STATUS.hfov deg | 52 | nothing, not even MSP2_INAV_FLIGHT_AXIS_ANGLE_OVERRIDE.angleTargetRoll deci-degrees | 15 |
| sensor.range  | HIGH_LATENCY.wp_distance m | 55 | nothing, not even MSP2_SENSOR_RANGEFINDER.distanceMm mm | 11 |
| attitude.eRoll  | RWS_POSE.accuracy_roll rad | 60 | nothing, not even MSP_SIMULATOR.stabilizedRoll | 7 |
| spin.eRoll  | RWS_POSE.accuracy_roll rad | 60 | nothing, not even MSP_SIMULATOR.stabilizedRoll | 7 |
| image.quality  | DATA_TRANSMISSION_HANDSHAKE.jpg_quality % | 52 | nothing, not even MSP2_SENSOR_OPTIC_FLOW.quality | 11 |
| spin.pitch  | MOTION_PLATFORM_STATE.vel_pitch rad/s | 52 | nothing, not even MSP2_INAV_OPTICAL_FLOW.bodyRateY degrees/s | 9 |
| sensor.type  | nothing, not even OBSTACLE_DISTANCE_3D.sensor_type | 19 | nothing, not even MSP2_INAV_SET_TEMP_SENSOR_CONFIG.type | 42 |
| track.eSlope  | GLOBAL_POSITION_SENSOR.epv m | 54 | nothing, not even MSP2_SENSOR_GPS.hdop HDOP * 100 | 6 |
| image.mime  | ENCAPSULATED_DATA.data | 50 | nothing, not even MSP_OSD_CHAR_WRITE.charData | 7 |
| point.ce  | nothing, not even TARGET_COORD.cep_desired m | 43 | nothing, not even MSP2_INAV_SET_GEOZONE_VERTEX.radius cm | 14 |
| spin.yaw  | nothing, not even AIS_VESSEL.turn_rate ddeg/s | 47 | nothing, not even MSP2_INAV_OPTICAL_FLOW.bodyRateX degrees/s | 9 |
| contact.modulation  | nothing, not even MLRS_RADIO_LINK_INFORMATION.band_str | 39 | nothing, not even MSP_SET_VTX_CONFIG.bandChanOrFreq | 16 |
| link.uid  | nothing, not even AUTOPILOT_VERSION.uid | 31 | nothing, not even MSP2_INAV_CUSTOM_OSD_ELEMENT.partValue | 19 |
| image.type  | nothing, not even ENCAPSULATED_DATA.data | 34 | nothing, not even MSP2_INAV_CUSTOM_OSD_ELEMENT.partType | 11 |
| event.time  | nothing, not even EVENT.event_time_boot_ms ms | 31 | nothing, not even MSP_BUILD_INFO.buildTime | 14 |
| vertex.hae  | nothing, not even GLOBAL_POSITION_SENSOR.alt m | 26 | nothing, not even MSP2_COMMON_SET_RADAR_POS.altitude cm | 19 |
| event.type  | nothing, not even OPEN_DRONE_ID_SELF_ID.description_type | 32 | nothing, not even MSP2_INAV_CUSTOM_OSD_ELEMENT.partType | 11 |
| contact.callsign  | nothing, not even ADSB_VEHICLE.callsign | 24 | nothing, not even MSP2_ADSB_VEHICLE.callsign | 19 |
| track.eCourse  | nothing, not even RANGING_BEACON.range_accuracy mm | 40 | nothing, not even MSP_RAW_GPS.groundCourse deci-degrees | 2 |
| contact.freq  | nothing, not even CELLULAR_STATUS.band_number | 34 | nothing, not even MSP_VTX_CONFIG.bandCount | 7 |
| link.mime  | nothing, not even TARGET_HANDOVER.match_media_type | 34 | nothing, not even MSP2_COMMON_SET_MSP_RC_LINK_STATS.sublinkID | 7 |
| contact.phone  | nothing, not even DEVICE_OP_WRITE.bus | 36 | nothing, not even MSP2_INAV_CUSTOM_OSD_ELEMENT.elementIndex | 4 |
| sensor.model  | nothing, not even DISTANCE_SENSOR.type | 24 | nothing, not even MSP2_INAV_TEMP_SENSOR_CONFIG.type | 15 |
| spin.roll  | nothing, not even MOTION_PLATFORM_STATE.vel_yaw rad/s | 23 | nothing, not even MSP_FAILSAFE_CONFIG.failsafeFWYawRate deg/s | 16 |
| request.to  | nothing, not even AUTOPILOT_VERSION.uid2 | 31 | nothing, not even MSP2_INAV_CUSTOM_OSD_ELEMENT.partValue | 6 |
| ellipse.minor  | nothing, not even FIGURE_EIGHT_EXECUTION_STATUS.minor_radius m | 31 | nothing, not even MSP2_INAV_SET_GEOZONE_VERTEX.radius cm | 6 |
| image.analysis  | nothing, not even CAMERA_CAPTURE_STATUS.image_status | 15 | nothing, not even MSP2_BLACKBOX_CONFIG.blackboxSupported | 20 |
| track.speed  | nothing, not even EKF_EXT.Airspeed m/s | 23 | nothing, not even MSP2_INAV_LOCAL_TARGET.velX cm/s | 11 |
| link.relation  | nothing, not even CAMERA_STATUS.event_id | 22 | nothing, not even MSP2_INAV_CUSTOM_OSD_ELEMENT.partType | 11 |
| request.authority  | nothing, not even DEVICE_OP_WRITE.request_id | 24 | nothing, not even MSP2_INAV_DRONECAN_ASYNC_RESULT.service_id | 8 |
| event.stale  | nothing, not even TARGET_HANDOVER.valid_until_usec us | 15 | nothing, not even MSP2_ADSB_VEHICLE.ttl s | 13 |
| image.north  | nothing, not even OBSTACLE_DISTANCE.increment_f deg | 19 | nothing, not even MSP_BOARD_ALIGNMENT.yawAlign deci-degrees | 8 |
| image.source  | nothing, not even CAMERA_FEEDBACK.cam_idx | 23 | nothing, not even MSP_OSD_CHAR_WRITE.charData | 2 |
| link.type  | nothing, not even OPEN_DRONE_ID_SELF_ID.description_type | 20 | nothing, not even MSP2_INAV_CUSTOM_OSD_ELEMENT.partType | 6 |
| event.start  | nothing, not even TARGET_SET_COORD.time_start us | 19 | nothing, not even MSP_BUILD_INFO.buildTime | 7 |
| event.access  | nothing, not even CAMERA_STATUS.event_id | 22 | nothing, not even MSP2_BLACKBOX_CONFIG.blackboxIncludeFlags | 2 |
| point.hae  | nothing, not even GPS2_RAW.alt_ellipsoid mm | 19 | nothing, not even MSP2_SENSOR_GPS.mslAltitude cm | 6 |
| ellipse.major  | nothing, not even FIGURE_EIGHT_EXECUTION_STATUS.minor_radius m | 16 | nothing, not even MSP2_INAV_SET_GEOZONE_VERTEX.radius cm | 7 |
| image.mimecsv  | nothing, not even FILE_TRANSFER_PROTOCOL.payload | 19 | nothing, not even MSP2_COMMON_SET_SETTING.settingValue | 2 |
| image.reason  | nothing, not even ADSB_VEHICLE.squawk | 14 | nothing, not even MSP2_INAV_STATUS.activeModes Bitmask | 6 |
| link.url  | nothing, not even DATA_STREAM.stream_id | 6 | nothing, not even MSP2_COMMON_SET_MSP_RC_LINK_STATS.validLink Boolean | 14 |
| remarks.time  | nothing, not even AVSS_PRS_SYS_STATUS.time_boot_ms ms | 14 | nothing, not even MSP_RTC.seconds Seconds | 6 |
| contact.hostname  | nothing, not even COLLISION.id | 14 | nothing, not even MSP_SET_NAME.craftName | 2 |
| remarks.keywords  | nothing, not even STATUSTEXT.id | 8 | nothing, not even MSP2_ADSB_VEHICLE_LIST.ttl | 7 |
| request.notify  | nothing, not even UAVCAN_NODE_STATUS.vendor_specific_status_code | 8 | nothing, not even MSP2_INAV_DRONECAN_NODES.health | 6 |
| request.priority  | nothing, not even PARAM_MAP_RC.param_value_min | 10 | nothing, not even MSP2_INAV_EZ_TUNE_SET.snappiness | 3 |
| ellipse.extrude  | nothing, not even OPEN_DRONE_ID_LOCATION.height_reference | 11 | nothing, not even MSP2_SENSOR_GPS.mslAltitude cm | 2 |
| image.georegistered  | nothing, not even CAMERA_IMAGE_CAPTURED.capture_result | 7 | nothing, not even MSP_COMP_GPS.gpsHeartbeat Boolean | 7 |
| event.opex  | nothing, not even SECURE_COMMAND_REPLY.operation | 7 | nothing, not even MSP_SET_SENSOR_CONFIG.opflowHardware | 7 |
| contact.dsn  | nothing, not even DEVICE_OP_WRITE.bus | 6 | nothing, not even MSP2_ADSB_VEHICLE_LIST.callsign | 7 |
| event.how  | nothing, not even MISSION_ITEM_INT.y | 7 | nothing, not even MSP_SIMULATOR.osdRleData | 6 |
| link.remarks  | nothing, not even CAMERA_FEEDBACK.flags | 6 | nothing, not even MSP2_COMMON_SET_RADAR_POS.linkQuality 0-4 | 7 |
| point.le  | nothing, not even NAV_CONTROLLER_OUTPUT.alt_error m | 6 | nothing, not even MSP_INAV_PID.headingHoldLpfFreq Hz | 6 |
| polyline.closed  | nothing, not even MAG_CAL_PROGRESS.completion_mask | 4 | nothing, not even MSP2_INAV_GEOZONE.vertexCount | 7 |
| ellipse.level  | nothing, not even EVENT.log_levels | 4 | nothing, not even MSP_VTXTABLE_POWERLEVEL.powerLevelIndex | 6 |
| polyline.level  | nothing, not even EVENT.log_levels | 4 | nothing, not even MSP_VTXTABLE_POWERLEVEL.powerLevelIndex | 6 |
| dxf.level  | nothing, not even EVENT.log_levels | 4 | nothing, not even MSP_VTXTABLE_POWERLEVEL.powerLevelIndex | 6 |
| remarks.source  | nothing, not even SMART_BATTERY_INFO.serial_number | 7 | nothing, not even MSP_WP_MISSION_SAVE.missionID | 3 |
| contact.email  | nothing, not even ADSB_VEHICLE.ICAO_address | 6 | nothing, not even MSP2_INAV_CUSTOM_OSD_ELEMENTS.maxElements | 2 |
| remarks.to  | nothing, not even GPS_RTK.iar_num_hypotheses | 6 | nothing, not even MSP_SET_WP.param1 Varies | 2 |
| request.wilcoby  | nothing, not even WIFI_CONFIG_AP.response | 6 | nothing, not even MSP_TX_INFO.rtcDateTimeIsSet | 2 |
| event.qos  | nothing, not even COMMAND_LONG.confirmation | 3 | nothing, not even MSP_SET_RTH_AND_LAND_CONFIG.rthAbortThreshold cm | 2 |
