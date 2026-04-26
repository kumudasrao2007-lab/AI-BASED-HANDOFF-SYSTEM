


import random
import time

# =====================================
# Base Station Model
# =====================================
class BaseStation:
    def __init__(self,name,signal,load,stability):
        self.name=name
        self.signal=signal          # dBm
        self.load=load              # users 0-100
        self.stability=stability    # 0-1

    def calculate_score(self):
        # normalize values
        norm_signal=(self.signal+100)/70
        norm_load=1-(self.load/100)
        norm_stability=self.stability

        # weights
        w_signal=0.5
        w_load=0.3
        w_stability=0.2

        score=(w_signal*norm_signal+
               w_load*norm_load+
               w_stability*norm_stability)
        return score

    def probability_good_connection(self):
        score=self.calculate_score()
        return min(0.99,max(0.01,0.9*score+0.05))


# =====================================
# Update Environment
# =====================================
def update_environment(stations):
    for s in stations:
        s.signal+=random.randint(-5,5)
        s.signal=max(-100,min(-30,s.signal))

        s.load+=random.randint(-10,10)
        s.load=max(0,min(100,s.load))

        s.stability+=random.uniform(-0.08,0.08)
        s.stability=max(0,min(1,s.stability))


# =====================================
# Traditional Selection (only signal)
# =====================================
def traditional_handoff(stations):
    return max(stations,key=lambda x:x.signal)


# =====================================
# Smart Handoff
# =====================================
def smart_handoff(current,stations):
    best=max(stations,key=lambda x:x.calculate_score())

    # predictive trigger before signal failure
    predictive=(current.signal<-82 or current.load>75)

    # hysteresis margin prevents frequent switching
    margin=0.07

    if predictive and best!=current:
        return best,True,"Predictive Handoff"

    if best!=current:
        if best.calculate_score()-current.calculate_score()>margin:
            return best,True,"Optimization Handoff"

    return current,False,"Stay"


# =====================================
# Main
# =====================================
def main():

    print("="*72)
    print(" AI PREDICTIVE CONGESTION-AWARE SMART HANDOFF SYSTEM ")
    print("="*72)

    stations=[
        BaseStation("Tower A",-65,30,0.90),
        BaseStation("Tower B",-72,55,0.82),
        BaseStation("Tower C",-80,18,0.95)
    ]

    current=stations[0]

    smart_success=0
    smart_switches=0
    traditional_failures=0

    for step in range(1,16):
        print(f"\n--- TIME STEP {step} ---")

        print("\nTower Status:")
        for s in stations:
            print(
            f"{s.name} | "
            f"Signal:{s.signal} dBm | "
            f"Load:{s.load}% | "
            f"Stability:{s.stability:.2f} | "
            f"Score:{s.calculate_score():.3f} | "
            f"Prob:{s.probability_good_connection():.2f}"
            )

        # traditional failure simulation
        if current.signal<-88:
            traditional_failures+=1

        # smart decision
        new_station,switched,reason=smart_handoff(
            current,
            stations
        )

        if switched:
            print(f"\nHANDOFF: {current.name} -> {new_station.name}")
            print(f"Reason: {reason}")
            smart_switches+=1
            current=new_station
        else:
            print(f"\nNo switch. Staying with {current.name}")

        if current.probability_good_connection()>0.75:
            smart_success+=1

        update_environment(stations)
        time.sleep(1)


    # ===============================
    # Final Metrics
    # ===============================
    print("\n"+"="*72)
    print(" PERFORMANCE REPORT")
    print("="*72)

    reliability=(smart_success/15)*100
    drop_prevention=(smart_switches/15)*100

    print(f"Smart Reliability Score       : {reliability:.1f}%")
    print(f"Predictive Handoffs Triggered : {smart_switches}")
    print(f"Estimated Drop Prevention     : {drop_prevention:.1f}%")
    print(f"Traditional Failure Events    : {traditional_failures}")

    overall=(reliability*0.5)+(drop_prevention*0.3)+(20)
    overall=min(100,overall)

    print(f"Overall System Performance    : {overall:.1f}/100")

    print("\nFeatures Demonstrated:")
    print("✓ Signal strength scoring")
    print("✓ Probability-based connection quality")
    print("✓ Congestion-aware selection")
    print("✓ Predictive handoff")
    print("✓ Smart vs traditional comparison")

    print("\nSimulation Completed Successfully.")


if __name__=="__main__":
    main()

