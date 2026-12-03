# CornfieldLabs Spectral Computer | RP2040 physical front end
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial licensing: CornfieldLabsllc@gmail.com
# Copy to Pico running MicroPython as main.py. Not tested on physical hardware.
from machine import Pin, PWM, ADC
import time, sys, json

sheets = [[Pin(4*i+j, Pin.IN, Pin.PULL_UP) for j in range(4)] for i in range(4)]
channels = [PWM(Pin(i)) for i in range(16,20)]
for ch in channels:
    ch.freq(20000)
    ch.duty_u16(0)
adc = ADC(26)

def once():
    out=[]
    for row in sheets:
        low=[i for i,p in enumerate(row) if p.value()==0]
        if len(low)!=1: raise ValueError('each sheet requires exactly one detent contact')
        out.append(low[0])
    return out

def read_sheets():
    a=once(); time.sleep_ms(20); b=once(); time.sleep_ms(20); c=once()
    if a!=b or b!=c:raise ValueError('unstable geometry read')
    return {'sheets':a,'mode':'physical-detent-read','hold_mode':'passive mechanical detent (design)'}

def sum_channels(values):
    if len(values)!=4 or any(v<0 or v>65535 for v in values):raise ValueError('four PWM values 0..65535 required')
    try:
        for ch,v in zip(channels,values): ch.duty_u16(v)
        time.sleep_ms(100)
        samples=[]
        for i in range(64):
            samples.append(adc.read_u16());time.sleep_ms(2)
        return {'adc_mean':sum(samples)/len(samples),'adc_min':min(samples),'adc_max':max(samples),'samples':len(samples),'mode':'physical-uncalibrated-sum'}
    finally:
        for ch in channels:ch.duty_u16(0)

print('CornfieldLabs spectral front end ready')
while True:
    try:
        line=sys.stdin.readline()
        if not line:time.sleep_ms(100);continue
        args=line.split()
        if args==['READ']:result=read_sheets()
        elif len(args)==5 and args[0]=='SUM':result=sum_channels([int(v) for v in args[1:]])
        else:raise ValueError('unknown command')
        print('OK '+json.dumps(result))
    except Exception as e:print('ERR '+str(e))
