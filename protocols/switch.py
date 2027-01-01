"""
WHAT HELPS TO SEE THAT TWO FIELDS MEAN THE SAME?

What:    The pieces of igor.py are switched on one at a time. The judges are the source code of INAV, which writes some variables into both protocols,
         and 34 fields of CoT. The machine sees neither.
Why:     To find out which piece does the work.
Expect:  Nothing was written down before it was run.
Result:  The line and the kind of thing do most of it: 75% first. The documentation finds the exact message, and makes the meaning less clear.
Again:   Without the letters <|endoftext|> that were read after every text by mistake: 71% for the line, 75% with the kind of thing.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
from igor import *
from scipy.optimize import linear_sum_assignment as lsa
Z=torch.load(SCR/"igor.pt"); G=Z["G"]; mk=[tuple(k) for k in Z["mk"]]; mi={k:i for i,k in enumerate(mk)}; P=np.array([g[0] for g in G]); K=np.array(Z["K"]); nm=[f"{g[1]}.{g[2]}" for g in G]
I={p:np.where(P==p)[0] for p in("MAV","MSP","CoT")}; MI={p:[i for i,k in enumerate(mk) if k[0]==p] for p in I}
def cen(H,ix): x=H[ix].to(CARD); return normalize(x-x.mean(0))
def std(s): return (s-s.mean())/s.std()
def head(h,a,b,ia=None,ib=None,mask=None):
    out=0
    for H in Z[h]:
        x,y=cen(H,ia),cen(H,ib); s=x@y.T
        r1=s.topk(min(10,s.shape[1]),1).values.mean(1,keepdim=True); r0=s.topk(min(10,s.shape[0]),0).values.mean(0,keepdim=True); out=out+std(2*s-r1-r0)   # a thing that is near everything is near nothing
    s=out/2
    return s if mask is None else torch.where(mask,s,torch.zeros_like(s))
KEY={ # what INAV itself writes into both. Only to judge with. (MSP): (exactly these), names that mean the same in any other message
"MSP_RAW_GPS.fixType":("GPS_RAW_INT.fix_type",r"^fix_type$"),"MSP_RAW_GPS.numSat":("GPS_RAW_INT.satellites_visible",r"satellites_visible|numSats|gps_nsat"),"MSP_RAW_GPS.latitude":("GPS_RAW_INT.lat GLOBAL_POSITION_INT.lat HIGH_LATENCY2.latitude",r"^lat(itude)?(_int)?$"),"MSP_RAW_GPS.longitude":("GPS_RAW_INT.lon GLOBAL_POSITION_INT.lon HIGH_LATENCY2.longitude",r"^(lon(gitude)?|lng)(_int)?$"),"MSP_RAW_GPS.altitude":("GPS_RAW_INT.alt GLOBAL_POSITION_INT.alt HIGH_LATENCY2.altitude",r"^alt(itude)?(_msl|_amsl)?$"),"MSP_RAW_GPS.speed":("GPS_RAW_INT.vel VFR_HUD.groundspeed HIGH_LATENCY2.groundspeed",r"^vel$|ground_?speed"),"MSP_RAW_GPS.groundCourse":("GPS_RAW_INT.cog",r"^cog$|course|^direction$"),
"MSP_GPSSTATISTICS.eph":("GPS_RAW_INT.eph GPS_RAW_INT.h_acc HIGH_LATENCY2.eph",r"^eph$|^h_acc$|horiz.*acc"),"MSP_GPSSTATISTICS.epv":("GPS_RAW_INT.epv GPS_RAW_INT.v_acc HIGH_LATENCY2.epv",r"^epv$|^v_acc$|vert.*acc"),
"MSP_ATTITUDE.roll":("ATTITUDE.roll",r"^roll$"),"MSP_ATTITUDE.pitch":("ATTITUDE.pitch",r"^pitch$"),"MSP_ATTITUDE.yaw":("ATTITUDE.yaw GLOBAL_POSITION_INT.hdg VFR_HUD.heading HIGH_LATENCY2.heading",r"^yaw$|^hdg$|^heading$"),"MSP2_INAV_FULL_LOCAL_POSE.roll":("ATTITUDE.roll",r"^roll$"),"MSP2_INAV_FULL_LOCAL_POSE.pitch":("ATTITUDE.pitch",r"^pitch$"),"MSP2_INAV_FULL_LOCAL_POSE.yaw":("ATTITUDE.yaw GLOBAL_POSITION_INT.hdg VFR_HUD.heading",r"^yaw$|^hdg$|^heading$"),"MSP2_INAV_FULL_LOCAL_POSE.localVelocityNorth":("GLOBAL_POSITION_INT.vx",r"^vx$|^vn$"),"MSP2_INAV_FULL_LOCAL_POSE.localVelocityEast":("GLOBAL_POSITION_INT.vy",r"^vy$|^ve$"),"MSP2_INAV_FULL_LOCAL_POSE.localVelocityUp":("GLOBAL_POSITION_INT.vz VFR_HUD.climb",r"^vz$|^vd$|climb"),"MSP2_INAV_FULL_LOCAL_POSE.localPositionUp":("GLOBAL_POSITION_INT.relative_alt VFR_HUD.alt",r"relative_alt|^z$"),
"MSP_RAW_IMU.gyroX":("ATTITUDE.rollspeed",r"rollspeed|xgyro|roll_rate"),"MSP_RAW_IMU.gyroY":("ATTITUDE.pitchspeed",r"pitchspeed|ygyro|pitch_rate"),"MSP_RAW_IMU.gyroZ":("ATTITUDE.yawspeed",r"yawspeed|zgyro|yaw_rate"),
"MSP_ALTITUDE.estimatedAltitude":("GLOBAL_POSITION_INT.relative_alt VFR_HUD.alt",r"relative_alt|altitude_relative|altitude_local"),"MSP_ALTITUDE.variometer":("VFR_HUD.climb GLOBAL_POSITION_INT.vz HIGH_LATENCY2.climb_rate",r"climb|^vz$|vario"),
"MSP_RC.rcChannels":("RC_CHANNELS.chan1_raw RC_CHANNELS_RAW.chan1_raw",r"^chan\d+_raw$|^channels$"),"MSP_SET_RAW_RC.rcChannels":("RC_CHANNELS_OVERRIDE.chan1_raw",r"^chan\d+_raw$|^channels$"),
"MSP_ANALOG.vbat":("SYS_STATUS.voltage_battery BATTERY_STATUS.voltages",r"^volt(age)?s?(_battery)?$"),"MSP2_INAV_ANALOG.vbat":("SYS_STATUS.voltage_battery BATTERY_STATUS.voltages",r"^volt(age)?s?(_battery)?$"),"MSP_BATTERY_STATE.vbatActual":("SYS_STATUS.voltage_battery BATTERY_STATUS.voltages",r"^volt(age)?s?(_battery)?$"),"MSP_ANALOG.amperage":("SYS_STATUS.current_battery BATTERY_STATUS.current_battery",r"^current(_battery)?$"),"MSP2_INAV_ANALOG.amperage":("SYS_STATUS.current_battery BATTERY_STATUS.current_battery",r"^current(_battery)?$"),"MSP_BATTERY_STATE.amperage":("SYS_STATUS.current_battery BATTERY_STATUS.current_battery",r"^current(_battery)?$"),"MSP_ANALOG.mAhDrawn":("BATTERY_STATUS.current_consumed",r"consumed|discharged"),"MSP2_INAV_ANALOG.mAhDrawn":("BATTERY_STATUS.current_consumed",r"consumed|discharged"),"MSP_BATTERY_STATE.mAhDrawn":("BATTERY_STATUS.current_consumed",r"consumed|discharged"),"MSP2_INAV_ANALOG.mWhDrawn":("BATTERY_STATUS.energy_consumed",r"energy_consumed"),"MSP2_INAV_ANALOG.percentageRemaining":("SYS_STATUS.battery_remaining BATTERY_STATUS.battery_remaining HIGH_LATENCY2.battery",r"remaining|state_of_charge|^battery$"),"MSP_ANALOG.rssi":("RC_CHANNELS.rssi RC_CHANNELS_RAW.rssi",r"rssi"),"MSP2_INAV_ANALOG.rssi":("RC_CHANNELS.rssi RC_CHANNELS_RAW.rssi",r"rssi"),
"MSP2_INAV_AIR_SPEED.airspeed":("VFR_HUD.airspeed HIGH_LATENCY2.airspeed",r"airspeed"),"MSP2_INAV_WIND.windSpeed":("HIGH_LATENCY2.windspeed",r"wind_?speed|^speed$"),"MSP2_INAV_WIND.windAngle":("HIGH_LATENCY2.wind_heading",r"wind_(heading|dir)|^direction$"),"MSP_STATUS_EX.cpuLoad":("SYS_STATUS.load",r"^load$|cpu"),"MSP2_INAV_STATUS.cpuLoad":("SYS_STATUS.load",r"^load$|cpu"),"MSP_RTC.seconds":("SYSTEM_TIME.time_unix_usec",r"time_unix|time_utc"),"MSP_NAV_STATUS.activeWpNumber":("MISSION_CURRENT.seq HIGH_LATENCY2.wp_num",r"^seq$|wp_num"),"MSP_WP_GETINFO.waypointCount":("MISSION_CURRENT.total MISSION_COUNT.count",r"^total$|^count$"),
"MSP_WP.waypointIndex":("MISSION_ITEM_INT.seq MISSION_ITEM.seq",r"^seq$"),"MSP_WP.action":("MISSION_ITEM_INT.command MISSION_ITEM.command",r"^command$"),"MSP_WP.latitude":("MISSION_ITEM_INT.x MISSION_ITEM.x",r"^lat(itude)?(_int)?$"),"MSP_WP.longitude":("MISSION_ITEM_INT.y MISSION_ITEM.y",r"^(lon(gitude)?|lng)(_int)?$"),"MSP_WP.altitude":("MISSION_ITEM_INT.z MISSION_ITEM.z",r"^$"),"MSP_WP.param1":("MISSION_ITEM_INT.param1 MISSION_ITEM.param1",r"^param1$"),"MSP_WP.param2":("MISSION_ITEM_INT.param2 MISSION_ITEM.param2",r"^param2$"),"MSP_WP.param3":("MISSION_ITEM_INT.frame MISSION_ITEM.frame",r"^frame$|^param3$"),
"MSP2_INAV_SET_GLOBAL_TARGET.latitude":("SET_POSITION_TARGET_GLOBAL_INT.lat_int",r"lat"),"MSP2_INAV_SET_GLOBAL_TARGET.longitude":("SET_POSITION_TARGET_GLOBAL_INT.lon_int",r"lon|lng"),"MSP2_INAV_SET_GLOBAL_TARGET.altitudeTarget":("SET_POSITION_TARGET_GLOBAL_INT.alt",r"^alt(itude)?$|target_alt"),"MSP2_INAV_SET_GLOBAL_TARGET.altitudeDatum":("SET_POSITION_TARGET_GLOBAL_INT.coordinate_frame",r"frame|alt.*type|height_ref"),
**{f"MSP2_ADSB_VEHICLE.{a}":(f"ADSB_VEHICLE.{b}",r) for a,b,r in (("icao","ICAO_address",r"ICAO"),("lat","lat",r"^lat"),("lon","lon",r"^lon"),("alt","altitude",r"^alt(itude)?$"),("heading","heading",r"^(heading|hdg)$"),("horVelocity","hor_velocity",r"hor_vel|ground_?speed"),("tslc","tslc",r"tslc"),("emitterType","emitter_type",r"emit"),("callsign","callsign",r"callsign|flight_id"))}}
at={n:i for i,n in reversed(list(enumerate(nm)))}; col={i:c for c,i in enumerate(I["MAV"])}
row=[k for k in KEY if k in at]; miss=[k for k in KEY if k not in at]; bad=[x for k in KEY for x in KEY[k][0].split() if x not in at]
def judge(S_,quiet=True):
    s=S_.cpu().numpy(); rr=list(I["MSP"]).index; one=[0,0]; three=[0,0]; W=[]
    for k in row:
        o=np.argsort(-s[pos["MSP"][at[k]]])[:3]; g=[nm[I["MAV"][c]] for c in o]; ex=set(KEY[k][0].split()); L=lambda n:n in ex or bool(re.search(KEY[k][1],n.split(".")[1],re.I))
        one[0]+=g[0] in ex; one[1]+=L(g[0]); three[0]+=any(x in ex for x in g); three[1]+=any(L(x) for x in g); W.append((k,L(g[0]),g))
    return one,three,W
pos={p:{i:c for c,i in enumerate(I[p])} for p in I}
N=None
CK={"point.lat":r"lat","point.lon":r"lon|lng","point.hae":r"ellipsoid|hae|geodetic","point.ce":r"h_acc|eph|hor.*acc|hacc","point.le":r"v_acc|epv|ver.*acc|vacc","event.time":r"time","event.start":N,"event.stale":N,"event.access":N,"event.qos":N,"event.opex":N,"event.how":N,"event.uid":N,
"track.course":r"cog|hdg|heading|course","track.speed":r"speed|vel","track.eCourse":r"hdg_acc|head.*acc|yaw.*acc","track.eSpeed":r"vel_acc|speed_acc","sensor.azimuth":r"yaw|azimuth|pan|heading|bearing","sensor.elevation":r"pitch|tilt|elev","sensor.roll":r"roll","sensor.fov":r"fov","sensor.vfov":r"vfov","sensor.north":N,"sensor.model":r"model","sensor.range":r"distance|range",
"contact.callsign":r"callsign|flight_id","contact.email":N,"contact.dsn":N,"contact.phone":N,"contact.modulation":N,"contact.hostname":N,"image.georegistered":N,"image.resolution":N,"image.url":r"ur[il]","image.fov":r"fov","image.size":r"size","image.analysis":N,"image.mime":N,"image.width":r"resolution_h|width|res_h","image.height":r"resolution_v|height|res_v","image.reason":N,"image.bands":N,"image.mimecsv":N,"image.north":N,"image.quality":r"quality",
"link.relation":N,"link.remarks":N,"link.mime":N,"remarks.source":N,"remarks.time":r"time","remarks.to":N,"remarks.keywords":N,"request.notify":N,"request.wilcoby":N,"request.authority":N,"ellipse.major":N,"ellipse.minor":N,"ellipse.angle":N,"ellipse.level":N,"ellipse.extrude":N,"polyline.closed":N,"vertex.lat":r"lat","vertex.lon":r"lon|lng","vertex.hae":r"ellipsoid|hae|geodetic",
"attitude.roll":r"roll","attitude.pitch":r"pitch","attitude.yaw":r"yaw","spin.roll":r"roll.?(speed|rate)|rate_roll|gyro","spin.pitch":r"pitch.?(speed|rate)|rate_pitch|gyro","spin.yaw":r"yaw.?(speed|rate)|rate_yaw|gyro"}
CK["track.course"]+="|direction"
def judge_cot(S_):
    s=S_.cpu().numpy(); has=[];non=[];hit=0
    for k,v in CK.items():
        if k not in at: continue
        r=s[pos["CoT"][at[k]]]; j=int(r.argmax()); (has if v else non).append(r[j]); hit+=bool(v) and bool(re.search(v,G[I["MAV"][j]][2].lower()))
    return hit,len(has),np.mean([[1.*(a>b)+.5*(a==b) for b in non] for a in has])
def group(p): 
    g=torch.tensor([mi[G[i][0],G[i][1]] for i in I[p]],device=CARD); u={m:c for c,m in enumerate(MI[p])}; return torch.tensor([u[int(x)] for x in g],device=CARD),len(MI[p])
def children(F,a,b):   # how well do the fields of one message find themselves in the other
    ga,na=group(a); gb,nb=group(b); R=torch.full((len(F),nb),-9.,device=CARD).scatter_reduce(1,gb.expand(len(F),-1),F,"amax"); C=torch.zeros(na,nb,device=CARD).index_add(0,ga,R); ca=torch.bincount(ga,minlength=na).clamp(min=1)
    Q=torch.full((na,F.shape[1]),-9.,device=CARD).scatter_reduce(0,ga[:,None].expand(-1,F.shape[1]),F,"amax"); E=torch.zeros(na,nb,device=CARD).index_add(1,gb,Q); cb=torch.bincount(gb,minlength=nb).clamp(min=1)
    n=torch.minimum(ca[:,None],cb[None]).float(); return torch.minimum(C/ca[:,None],E/cb[None])*.5+torch.maximum(C/ca[:,None],E/cb[None])*.5, n
def build(a,b,use,rounds=0,show=False):
    ia,ib=I[a],I[b]; F=0; n=0
    for h in ("line","ins","val","nam"):
        if h in use:
            mask=None
            if h=="val": va=torch.tensor([bool(G[i][5]) for i in ia],device=CARD); vb=torch.tensor([bool(G[i][5]) for i in ib],device=CARD); mask=va[:,None]&vb[None]
            F=F+head(h,a,b,ia,ib,mask); n+=1
    if "kind" in use:
        ka,kb=K[ia],K[ib]; same=torch.tensor(ka[:,None]==kb[None],device=CARD); known=torch.tensor((ka!="")[:,None]&(kb!="")[None],device=CARD); F=F+torch.where(known,torch.where(same,1.,-3.),0.)
    base=F; ga,_=group(a); gb,_=group(b); M0=0
    if "md" in use: M0=M0+head("md",a,b,MI[a],MI[b])
    if "doc" in use: h=Z["has"]; M0=M0+head("doc",a,b,MI[a],MI[b],(h[MI[a]][:,None]&h[MI[b]][None]).to(CARD))
    M=M0
    if torch.is_tensor(M0) and rounds==0: F=base+M0[ga][:,gb]
    for _ in range(rounds):
        C,cnt=children(F,a,b); M=M0+std(C)*(cnt>1); F=base+M[ga][:,gb]
    return F,M
if __name__=="__main__":
    print("SW judges:",len(row),"fields that INAV writes into both | not found",miss,bad)
    runs=[("the line alone",("line",),0),("+ inside its message",("line","ins"),0),("+ its values",("line","ins","val"),0),("+ what kind of thing",("line","ins","val","kind"),0),("+ what the message is",("line","ins","val","kind","md"),0),("+ the documentation",("line","ins","val","kind","md","doc"),0),("+ round and round, 1",("line","ins","val","kind","md","doc"),1),("+ round and round, 5",("line","ins","val","kind","md","doc"),5),("everything, without the documentation",("line","ins","val","kind","md"),5),("only line, kind, round and round",("line","kind"),5),("everything and the names",("line","ins","val","kind","md","doc","nam"),5)]
    print("SW %-42s %s"%("","INAV: exact 1st/3 | same meaning 1st/3  || CoT: right first, of 34 | has one against has none"))
    for t,u_,r in runs:
        o,h,_=judge(build("MSP","MAV",u_,r)[0]); c=judge_cot(build("CoT","MAV",u_,r)[0]); n=len(row); print("SW %-42s %3.0f /%3.0f      | %3.0f /%3.0f        || %2d of %d | %.2f"%(t,100*o[0]/n,100*h[0]/n,100*o[1]/n,100*h[1]/n,*c),flush=True)
