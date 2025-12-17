# Power measurements for a set of antennas with adequate farfield

The antennas were placed in with a 25 cm RG223 coax cable from the tranciever to ensure 15cm free space in all direcitions and 300x Lora packets were transmitted with various settings

```
,n,sf,bw,cr,pwr,pa,br [bits/s],t_est [s],t_meas [s],Q [mC],I_avg [mA]
```

n is an index for debugging...
sf, bw, cr, pwr, is the typical lora paramters. 
PA is whether or not the PA_Boost pin was used, which it was...
br is the estimated bitrate, not implemented at this test
t_est is the time on air calculation.
t_meas was the determined time on air, by observation of the power consumption..
I_avg, and Q are the average current draw, and utilized charge for a transmission within the T_s timespan (Trust I_avg the most as it does not make assumptions of the supply voltage)