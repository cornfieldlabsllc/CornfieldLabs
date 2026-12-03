#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# CornfieldLabs Collatz Omega XXI | The Complete Arithmetic Engine
# Robert W. Jones | CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# License: https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial uses not permitted by the license require separate authorization.
# Commercial licensing: CornfieldLabsllc@gmail.com
"""All 21 original Collatz modules, two supporting engines, historical evidence,
proof notes, and references in one self-contained Python distribution.

Universal Collatz proof status: OPEN.
Run without arguments to list the architectures; use --help for commands.
Original source is embedded in readable literals and restored byte-for-byte
before running. Nothing is executed merely by importing this file.
"""
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

MODULES = ['CornfieldLabs_Collatz_Omega.py', 'CornfieldLabs_Collatz_Persistent_Descent.py', 'CornfieldLabs_Collatz_Collective_Convergence.py', 'CornfieldLabs_Collatz_Recursive_Closure.py', 'CornfieldLabs_Collatz_Arithmetic_Extinction.py', 'CornfieldLabs_Collatz_Arithmetic_Rigidity.py', 'CornfieldLabs_Collatz_Spectral_Equilibrium.py', 'CornfieldLabs_Collatz_Spectral_Carry_Closure.py', 'CornfieldLabs_Collatz_Binary_Extinction.py', 'CornfieldLabs_Collatz_Complexity_Contraction.py', 'CornfieldLabs_Collatz_Spectral_Discrepancy.py', 'CornfieldLabs_Collatz_Arithmetic_Transport.py', 'CornfieldLabs_Collatz_Singularity_Exclusion.py', 'CornfieldLabs_Collatz_Dual_Arithmetic_Closure.py', 'CornfieldLabs_Collatz_Adaptive_Equilibrium.py', 'CornfieldLabs_Collatz_Spectral_Memory_Collapse.py', 'CornfieldLabs_Collatz_Arithmetic_Burst_Extinction.py', 'CornfieldLabs_Collatz_Inverse_Basin_Completion.py', 'CornfieldLabs_Collatz_Population_Collapse.py', 'CornfieldLabs_Collatz_Final_Harvest.py', 'CornfieldLabs_Collatz_Critical_Mass_Extinction.py']
SUPPORT = ['CornfieldLabs_Ramanujan_Protocol.py', 'agent_gi_conjecture_generator.py']
REPLAY_ARGS = {1: ['verify', 'COLLATZ_OMEGA_EVIDENCE.json', '--pin', 'ba3e615c12c2a3ef39b7071fae4a1aed6872711710f0bdd1888c24d71c59855a'], 2: ['verify', 'COLLATZ_PERSISTENT_EVIDENCE.json', '--pin', '4026450c7818d18398e421d885ccf662380f2389d7d2098bdb6540d5e84bb4f7'], 3: ['--verify', 'COLLATZ_COLLECTIVE_EVIDENCE.json', '--pin', 'c944de36c670770122ee2775173456cd4b51bc8ba7537308cb66788f3432c20e'], 5: ['verify', 'COLLATZ_EXTINCTION_DELTA_EVIDENCE.json', '--pin', '0a5c960709af30076a870cf98f974a097d6e3da85386a794f123c02e4d8cef42'], 6: ['verify', 'COLLATZ_RIGIDITY_EVIDENCE.json', '--pin', '4a1a627bd44f1828f9204b056aeee9f616f10e182fdaae6a569629b9aa16b94f'], 7: ['verify', 'COLLATZ_SPECTRAL_EQUILIBRIUM_EVIDENCE.json', '--pin', 'd10abd12ae6ef7d8c3d1cb42290bcfd05fd1e12a1da64cd6562cac6bf04a8d2c'], 8: ['verify', 'COLLATZ_CARRY_EVIDENCE.json', '--pin', '3996943338d5a6362ebbece64f2a148f59c1ccf81c17ea9738afa1dcfd895fca'], 9: ['verify', 'COLLATZ_THETA_EVIDENCE.json', '--pin', '9529388ab1a8eac3216355600f3cb732f90bdfb5bfa072f624f76b553976ea2f'], 10: ['verify', 'COLLATZ_PSI_EVIDENCE.json', '--pin', '3674bc9c85acac1eb61069291b607f9aa0576edb490fb1fcf2926155fcf4836f'], 11: ['verify', 'COLLATZ_CHI_EVIDENCE.json', '--pin', '01864b4bc6ba68c0588da3cc658cdad8b50e6e00b5ccc1fe4cc57dad25379b81'], 12: ['verify', 'COLLATZ_Z_EVIDENCE.json', '--pin', '206a56d8a8c1e95022b7c38277d176d78800ae17ea2581c1572b83438495bd64'], 13: ['verify', 'COLLATZ_INFINITY_EVIDENCE.json', '--pin', '3e647eb2f1e06a8e8e36adfbbf6d085a2d7aefca27bf2230657ad97c93903046'], 14: ['verify', 'COLLATZ_DUAL_EVIDENCE.json', '--pin', '9e17f01dc93651cd0005db99927c074719010b22167a984d6d844497e7c49c18'], 15: ['verify', 'COLLATZ_ADAPTIVE_EVIDENCE.json', '--pin', '0b926ae57217956e0757e6990f2cbf4207507dde5bb3f6d7689bea6c7b69a9ae'], 16: ['verify', 'COLLATZ_MEMORY_COLLAPSE_EVIDENCE.json', '--pin', '2ba466395f08b039933f32dbe1e8dcfa052204e7dfad870390171f196f09ead4'], 17: ['verify', 'COLLATZ_BURST_EVIDENCE.json', '--pin', '11e5ff0908adb3fa5396cea46dc2bcb6ee40abc4513ba4ef17784f3631f98104'], 18: ['verify', 'COLLATZ_BASIN_EVIDENCE.json', '--pin', '4fb1cb6ec2b888eead7781c04cdb221a6f5d87558e9d62104a0f94f7de8a614a'], 19: ['--verify', 'COLLATZ_POPULATION_EVIDENCE.json'], 20: ['--verify', 'COLLATZ_FINAL_HARVEST_EVIDENCE.json'], 21: ['--verify', 'COLLATZ_CRITICAL_MASS_EVIDENCE.json']}

# Exact SHA-256 for every embedded file.
MANIFEST = {'COLLATZ_ADAPTIVE_EVIDENCE.json': '7d46b606eb47264332bc2121afb3b1bcc7ae2eef602531a38e41882965c96966', 'COLLATZ_ADAPTIVE_RESULTS.txt': 'a33e56ae4aa1001c3fb208c04bca16862edfe2f228b01f8df817c0d52b66719a', 'COLLATZ_BASIN_EVIDENCE.json': '7dd79056adc8cf2943b29ad682e9c47cf2ba40d7fdd88f1670ee4c0f35a59c91', 'COLLATZ_BASIN_RESULTS.txt': 'e0ad029b65977d8226657abd3d229af60a261ddcf49b85c245b0f64737540d3e', 'COLLATZ_BURST_EVIDENCE.json': 'ce7c1402904036d545edced1825eecd7763f5e3e0d462f3949a552f6cd5034c6', 'COLLATZ_BURST_RESULTS.txt': '9469fb3597ed29c1936d8a7041290868ba6488d10620cd7d9177f60491d7f04c', 'COLLATZ_CARRY_EVIDENCE.json': '1f3055e26cb228596c157246037e4f634297991b478d0cdce184d9d269a88202', 'COLLATZ_CARRY_RESULTS.txt': '4e0eecb55e358fbfe710f74d5b2a3bb1527c0a6c4bfc91ddff8304f27fb337b8', 'COLLATZ_CHI_EVIDENCE.json': '9e17f367695fb839f3ad086bfda9a3632cc902b1a6c0c145e78d96ff768cf113', 'COLLATZ_CHI_RESULTS.txt': 'ca0998269023a7c27600b0a0f59abf4e750131d3873c96f85012b47ccc9c60d6', 'COLLATZ_COLLECTIVE_EVIDENCE.json': 'c944de36c670770122ee2775173456cd4b51bc8ba7537308cb66788f3432c20e', 'COLLATZ_COLLECTIVE_RESULTS.txt': '3bc41d9820216bb2580f4a4a4faec80de3ef419a4bfc2431ddc6d1237f98332f', 'COLLATZ_CRITICAL_MASS_EVIDENCE.json': '7a002f751081072eca3a74e807a263b1ce4e2c9d6658f4b7e05efc9694dd3ac0', 'COLLATZ_CRITICAL_MASS_RESULTS.txt': 'd60a703e1aa8b0acbf1c56f0a89912a07946d5341dc6b0f6e90cafd874a9405e', 'COLLATZ_DUAL_EVIDENCE.json': '340b2b1512eab4d0ceba856964f6c0783afcd32ee696b8e84dcf03ce0379fdbe', 'COLLATZ_DUAL_RESULTS.txt': '1a7669d3faa5676425ba4984d38afb4fcf33591c2c5f72841c1cce353cd31f14', 'COLLATZ_EXTINCTION_DELTA_EVIDENCE.json': '4f2724542f5583713e0a14b6bc6149e8c5dca9a4fb2522445e025761f0a3dcc6', 'COLLATZ_FINAL_HARVEST_EVIDENCE.json': '02eeaf05a65da40a36552b95a73e2c6736bfe33299146ce651c6ce9eecbac1d9', 'COLLATZ_FINAL_HARVEST_RESULTS.txt': '6a715b082c1d0952bee3f91170e09117c4aacbf85bca1ab79482ff6f85cc5988', 'COLLATZ_INFINITY_EVIDENCE.json': 'ebb52930cb0e3636276d48169b49b8d2ba03f534a1f8c1e5633cceb2280e9330', 'COLLATZ_INFINITY_RESULTS.txt': '9ab62788dcd35d9ed98c591b06e2ed8034e744562448962aa96ccf798a7655a2', 'COLLATZ_MEMORY_COLLAPSE_EVIDENCE.json': 'f63ea29112aace1434860fa96b3a0d9cb63a2dd4a4712111717870e3341bd54a', 'COLLATZ_MEMORY_COLLAPSE_RESULTS.txt': '608c0d8654d3029b579c3ba094d6cc0ff46f9b78938c2f03b4493737eb366658', 'COLLATZ_OMEGA_EVIDENCE.json': 'ce35b4a5d68f588a52c410ca35f543a4dd7346722a0113732ab819efd1d8accc', 'COLLATZ_OMEGA_RESULTS.txt': '9cf480ecd7e03c0dfcf07c778c2420a9184a4bf253ecd394db94ce02ee6b5155', 'COLLATZ_PERSISTENT_EVIDENCE.json': '74a8fc812b3b933f5e1b456cd25b9e35bc109e9c7c845d46f5ec9376a6aa32a8', 'COLLATZ_PERSISTENT_RESULTS.txt': 'fe806c439effebae33eb78c987f6981ad5f4e1e8b79462a95bd149f912b3a52e', 'COLLATZ_POPULATION_EVIDENCE.json': '9c918c63503224c50da556365af75cb1b014a6bb4e97f568eb7ce59af0b94c42', 'COLLATZ_POPULATION_RESULTS.txt': 'bd4de4ea17f105a9720a613e988e1d823f0bfd7bb81b473c1fc36e20e617ff9f', 'COLLATZ_PSI_EVIDENCE.json': 'dc1eb6e88dd9d7da26d266d54c59513cfdeb056d9c28242808a172e9e4ef20de', 'COLLATZ_PSI_RESULTS.txt': 'e3496f0252150f7a65bdc7f6150ea22f90e312df2daec36b527b51e9370a4c3d', 'COLLATZ_RECURSIVE_RESULTS.json': 'd0db73956b3fdbb6bc9b1f267a79d4f5cbc715a192f5b3cb058c06e4f0814621', 'COLLATZ_RIGIDITY_EVIDENCE.json': '957a476aca043ab113afa7c3be11bb6de4934206199dcc670cb0038724dca7f2', 'COLLATZ_SPECTRAL_EQUILIBRIUM_EVIDENCE.json': '6d90005f44aedd109968ccd2e2f517bd9b9d6a94bc1666a9ae15a6050c873760', 'COLLATZ_SPECTRAL_EQUILIBRIUM_RESULTS.txt': '0f56dca9dc1ebc52f5a70925120fbc32f8af3c0a7e4b4aa799855adf7aa0afd5', 'COLLATZ_THETA_EVIDENCE.json': 'ce4520792ddc2d160e3c67d99e33a267f04fb74e4058245a241a8b14dfe12460', 'COLLATZ_THETA_RESULTS.txt': 'ad15e55ca70311100d6c63e90f5f1e04aff68b2c44b6e9b94cc3cb8c691a6583', 'COLLATZ_Z_EVIDENCE.json': 'efefc310a9dcbe610b7ef12968fe621b7585a5da74e60adaa4e7cf606def7c66', 'COLLATZ_Z_RESULTS.txt': '28d918dc7d91151520471c8245f0c37fddc522d4396eddc737dc9b20692a452a', 'CornfieldLabs_Collatz_Adaptive_Equilibrium.py': '43548aeb8e79850c5edab7458a37812d25e2a02ee02df077424798f5bb9f888b', 'CornfieldLabs_Collatz_Arithmetic_Burst_Extinction.py': '14b1d1db4df9b2db980ab38be3982079d6fb0c4df7edf5c183719dc31fc7cd24', 'CornfieldLabs_Collatz_Arithmetic_Extinction.py': '26e420ef0f86447a4541f517a94a018819b95b53ae3b32bc008717b1f56dbcf9', 'CornfieldLabs_Collatz_Arithmetic_Rigidity.py': 'ef26abeb9a9985ecd2b10edf58c604554ececdbe2add7dac5d717a627f33e854', 'CornfieldLabs_Collatz_Arithmetic_Transport.py': '38f6dbc3e7cf36bc73451c1eb0e55130a6f7401cee20b045a0d776180ed8330e', 'CornfieldLabs_Collatz_Binary_Extinction.py': 'b28c490e554262c4bd68e2aa0f5cc92e62d0da99e47cd1ebf15497ed0a39c47b', 'CornfieldLabs_Collatz_Collective_Convergence.py': '1e0f2535f108c8e3a10545aa02e251656127d6290e6b83d26358703c92f6f329', 'CornfieldLabs_Collatz_Complexity_Contraction.py': '833fdd41db0dad3c61e1fc0aceade22d9c6bb2d9113a8ac9d8b2739851ea5380', 'CornfieldLabs_Collatz_Critical_Mass_Extinction.py': 'd84c96f83e66ea4045b6c1e0eb58561d0b8d3a86a0b0cc86708e0805bd472658', 'CornfieldLabs_Collatz_Dual_Arithmetic_Closure.py': 'eb3f59e03be7d48ef490a747b4ef175427f80f4464cb797fff9c1f875ed93cc6', 'CornfieldLabs_Collatz_Final_Harvest.py': '592d33828f82bbde373b10dc9f420e7cdf6166284c76187be252fcb963590850', 'CornfieldLabs_Collatz_Inverse_Basin_Completion.py': 'c9085a17ea9286d35198696afb267c2563f297236d64ee280eaad12606bcd8eb', 'CornfieldLabs_Collatz_Omega.py': '7b6e582d503c4763bffdecf056bd33b892f8a41f233ae86273115a43d0754ebe', 'CornfieldLabs_Collatz_Persistent_Descent.py': '929394d79caf76652a9c2f5898ba88416ce021d0a37f3ec9064fe217276ebdcc', 'CornfieldLabs_Collatz_Population_Collapse.py': '3f925beb5b6cc0c7c5197066d9e65b9443fe542ef047d5cca8875bc8024c5232', 'CornfieldLabs_Collatz_Recursive_Closure.py': 'f26d3b8b37a9e75285a1e152d6a669f900f52b1e0233d13a905fb20581725899', 'CornfieldLabs_Collatz_Singularity_Exclusion.py': '7ff560950dc8eff3692fd843bd0a1e02b2bf59c973de44b84efc1c51cc96e29b', 'CornfieldLabs_Collatz_Spectral_Carry_Closure.py': '571d84fbea440bfc92ad2db942e7ab9d8d2a544d88a22c2151062188b5510029', 'CornfieldLabs_Collatz_Spectral_Discrepancy.py': '7c5bc9f0f536efbc132662bf1efd6f419a41cc3acbfbef027175ca9c5e902d71', 'CornfieldLabs_Collatz_Spectral_Equilibrium.py': '68d0590146c017f141b42d6ecd6fef222c24f7f7682e65e5cdcd68ea7ff13535', 'CornfieldLabs_Collatz_Spectral_Memory_Collapse.py': '9ff1d47ef2b8a637e7e08e48863ec190d54c6ec2590f44eeb6cfb0dd57fe311d', 'CornfieldLabs_Ramanujan_Protocol.py': 'c7b4ab96aec44b17946a09d80f23a3cb2a4a85e7689daee8babdc1c901ee9629', 'README_COLLATZ_ADAPTIVE_EQUILIBRIUM.md': '695724ee461b4f2e864e37dc49e5afc4fdb50684c0a8515124ab4761e2129870', 'README_COLLATZ_ARITHMETIC_BURST_EXTINCTION.md': 'a542ebafc3721225dda3bd9f014f4c58acaf78ec8e0b939b1a1c96308a444228', 'README_COLLATZ_ARITHMETIC_EXTINCTION.md': '8a14e76ef92b7c23bb04fed9f12949f5a31e117f88eef59b8e2206bc2b813db4', 'README_COLLATZ_ARITHMETIC_RIGIDITY.md': 'b99ef10d2fc3deaff1af139d46054a244baf5dc99595f3753e5ed157b9583a9a', 'README_COLLATZ_ARITHMETIC_TRANSPORT.md': '5888f2ae7517ccedcf0dbe662458cfc174d99c29605ce3ee9450d9ba48defdd0', 'README_COLLATZ_BINARY_EXTINCTION.md': 'bc4813bc1ea641d074dc8407c941cf47a21d7a859353ef2379d39e39bf7fa924', 'README_COLLATZ_COLLECTIVE_CONVERGENCE.md': '3ef46c12cec7c4c412beeab1d49a7d739a5afc86a73150b0f325ccf98f84f017', 'README_COLLATZ_COMPLEXITY_CONTRACTION.md': 'bf60ff5d2554cb109e2b803f8c93768c7e738e8bc856af3ac547860ec700387c', 'README_COLLATZ_CRITICAL_MASS_EXTINCTION.md': '72ab7843b84b32ae3467463f7ac0106003fef935753abc69bf0f773b4f407f84', 'README_COLLATZ_DUAL_ARITHMETIC_CLOSURE.md': 'da5a75ba622afaa1e8c7a32c87de0c373cdaaebe960362128bd20bb266e33157', 'README_COLLATZ_FINAL_HARVEST.md': 'fc5bd032329e9d224aaad850bdcc9f0becb0aa370bf04715b710f9616571dfb5', 'README_COLLATZ_INVERSE_BASIN_COMPLETION.md': '5975370e9f415ed453a8a65e6886ab88fe84a8956d35155ab4400bc7fb0d5620', 'README_COLLATZ_OMEGA.md': '134829a6034708d70ece6875ebb3d210a22d86b971d54270fd0fbd880bd623f7', 'README_COLLATZ_PERSISTENT_DESCENT.md': '5fc438fcfce4bd157a81d69ce7ed405f644290b877123676275abe723f077ed1', 'README_COLLATZ_POPULATION_COLLAPSE.md': '7d886b9e8d796d44a9e4980d2c9d95f2bd21f8b9b24d34af2690b4fa82b65917', 'README_COLLATZ_RECURSIVE_CLOSURE.md': '090711a0f16f21c96fd46e6f9d405c5a9f7a29a5b477811a0624a5de90de4d3b', 'README_COLLATZ_SINGULARITY_EXCLUSION.md': '72e58a3b5ba3251bea8ab0d8589aec912475d737bee62b12ef24b9d0edb8b766', 'README_COLLATZ_SPECTRAL_CARRY_CLOSURE.md': '7906c1d3041b5c6e55f55bebe1bd16bb197574676a92ac69b546e07a5bc69876', 'README_COLLATZ_SPECTRAL_DISCREPANCY.md': 'e1ea7aed356fd395dd99233060f987074216bd28a8e5f1a59e582e3eb669e990', 'README_COLLATZ_SPECTRAL_EQUILIBRIUM.md': '83ee7c935d2eb62d01838d63ed268f30959b173ed9908554fe7a892ed5800f71', 'README_COLLATZ_SPECTRAL_MEMORY_COLLAPSE.md': '9a95a9aa60ca1af2333ea9191c017a98c16f67335b505cbca7b1b68c71443aa4', 'agent_gi_conjecture_generator.py': 'd27a5eb1e6ce177bcdab1807fb70ca68a733eb82657d8137883db8e1187ac0ce', 'critical_mass_replay.log': '21e0fbdc06e7c5175587967c7a520d50c7d884551a1212020a4e4cb77486d0ca', 'final_harvest_replay.log': 'ae2e9e5016aeaad36c3fe0c2f2f15bae5ee322e8c0c187f4a58ad3c506df90b0', 'REFERENCES_AND_SOURCES.md': '761e3fff4488e705b93f2645823f34649a0ef558a48015969f6f6d7f6543bf97', 'LICENSE_NOTICE.txt': '05bc17e891deca0111141e1b38c50fb7f1361e4be5a92983f7a177bf27af3c3a', 'README.md': '7a4407c2aa2286006bcba7aa58513bbdcd128b969bd677bb97a9b5807087275e'}

# BEGIN HISTORICAL SOURCE AND DOCUMENTATION
FILES = {}

# ========================================================================
# CornfieldLabs_Collatz_Omega.py
FILES['CornfieldLabs_Collatz_Omega.py'] = r'''#!/usr/bin/env python3
"""Collatz Omega | Ramanujan Protocol arithmetic extension.
Exact residue-class descent, counterexamples and sealed evidence.
Requires CornfieldLabs_Ramanujan_Protocol.py beside this file (ledger only).
No external dependencies. Collatz remains OPEN.
"""
import argparse, json, pathlib, hashlib, time, math
from fractions import Fraction
import CornfieldLabs_Ramanujan_Protocol as ram

LEVELS=(8,16,32,64,128,256,512,1024,2048,4096)

def require(ok,msg):
    if not ok: raise ValueError(msg)

def T(n): return (3*n+1)//2 if n&1 else n//2

def survey(depth):
    # Each state aggregates counts and maximum affine intercept of surviving
    # parity prefixes. A prefix survives iff every slope has been >= 1.
    p={0:(1,0)}; power=[3**i for i in range(depth+1)]; bound=0; rows=[]
    for k in range(1,depth+1):
        d=1<<k;q={};cross=0
        for o,(c,b) in p.items():
            for e in (0,1):
                j=o+e; bb=(1+2*e)*b+e*(d//2)
                if power[j]<d:
                    cross+=c;bound=max(bound,bb//(d-power[j]))
                else:
                    cc,b0=q.get(j,(0,0));q[j]=(cc+c,max(b0,bb))
        require(sum(c for c,b in q.values())+cross==2*sum(c for c,b in p.values()),'partition')
        p=q
        if k in LEVELS or k==depth:
            rows.append(dict(depth=k,survivors=sum(c for c,b in p.values()),classes=d,intercept_threshold=bound,states=len(p)))
    return rows

def independent_survey(depth):
    # Separate recurrence: gather from each possible predecessor; never use
    # the forward producer's state-transition or partition logic.
    counts=[1]; maxima=[0]; a=1; cutoff=0; records=[]; bound=0
    for k in range(1,depth+1):
        a*=2
        while 3**cutoff<a: cutoff+=1
        c=[0]*(k+1); b=[-1]*(k+1)
        for j in range(k+1):
            v=counts[j] if j<len(counts) else 0
            w=counts[j-1] if j else 0
            if v+w==0:continue
            candidates=[]
            if v:candidates.append(maxima[j])
            if w:candidates.append(3*maxima[j-1]+a//2)
            z=max(candidates)
            if j<cutoff:bound=max(bound,z//(a-3**j))
            else:c[j]=v+w;b[j]=z
        counts,maxima=c,b
        if k in LEVELS or k==depth:records.append(dict(depth=k,survivors=sum(c),classes=a,intercept_threshold=bound,states=sum(x>0 for x in c)))
    return records

def exhaustive_residues(k):
    # Independently check the parity-vector bijection and the exact maximum
    # threshold using actual integer orbits of all representatives.
    p=0;bound=0;words=set()
    for r in range(1<<k):
        n=r;x=r;A=1;B=0;word=0;first=None
        for j in range(1,k+1):
            e=x&1;word|=e<<(j-1);x=T(x);A*=1+2*e;B=(1+2*e)*B+e*(1<<(j-1))
            require((A*n+B)==(x<<j),'affine identity')
            if A<(1<<j) and first is None:first=(j,B//((1<<j)-A))
        words.add(word)
        if first is None:p+=1
        else:bound=max(bound,first[1])
    require(len(words)==1<<k,'parity vectors not bijective')
    return p,bound

def finite_check(limit,cap=100000):
    # Strong induction: once an orbit drops below its starting integer,
    # all smaller positive starts have already been verified.
    max_steps=0;record=1
    for n in range(2,limit+1):
        x=n;s=0
        while x>=n and s<cap:x=T(x);s+=1
        require(0<x<n,f'finite descent unresolved at {n}')
        if s>max_steps:max_steps=s;record=n
    return dict(verified_through=limit,max_first_descent_steps=max_steps,record_start=record)

def barrier(k):
    # The all-odd prefix has a positive representative divisible by 3,
    # even after the elementary reverse-predecessor filter.
    d=1<<k;n=d-1
    while n%3:n+=d
    x=n
    for j in range(1,k+1):
        require(x&1,'expected odd prefix');x=T(x)
        require(x==3**j*((n+1)>>j)-1 and x>n,'barrier failure')
    return dict(k=k,start=n,end=x,claim='No uniform finite first-descent horizon')

def verify_payload(rows):
    require(len(rows)==4,'wrong payload size')
    plan,table,finite,challenge=rows
    k=plan['depth'];require(1<=k<=4096,'depth policy')
    require(plan['protocol_sha256']==ram.sha(pathlib.Path(ram.__file__).read_bytes()) and plan['source_sha256']==ram.sha(pathlib.Path(__file__).read_bytes()),'source mismatch')
    require(1<=finite['verified_through']<=10000000,'finite range policy')
    expected=independent_survey(k);require(expected==table,'symbolic recurrence mismatch')
    for j in range(1,min(k,12)+1):
        s=survey(j)[-1];require(exhaustive_residues(j)==(s['survivors'],s['intercept_threshold']),'exhaustive mismatch')
    require(finite['verified_through']>=table[-1]['intercept_threshold'],'unverified finite boundary')
    require(finite_check(finite['verified_through'])==finite,'finite induction mismatch')
    require(challenge==[barrier(j) for j in (1,8,32,128,1024)],'challenge mismatch')
    return True

def run(depth,limit,out):
    t=time.perf_counter();plan=dict(depth=depth,claim='Every positive integer reaches 1',status='OPEN',protocol_sha256=ram.sha(pathlib.Path(ram.__file__).read_bytes()),source_sha256=ram.sha(pathlib.Path(__file__).read_bytes()))
    table=survey(depth);finite=finite_check(max(limit,table[-1]['intercept_threshold']));challenge=[barrier(j) for j in (1,8,32,128,1024)]
    rows=[plan,table,finite,challenge];require(verify_payload(rows),'replay failed')
    ledger,pin=ram.chain(rows)
    payload=dict(ledger=ledger,pin=pin)
    pathlib.Path(out).write_bytes(ram.canonical(payload))
    print('depth | remaining fraction | finite boundary | compressed states')
    for r in table:print(r['depth'],f"{float(Fraction(r['survivors'],r['classes'])):.12e}",r['intercept_threshold'],r['states'])
    print('finite:',finite,'\nledger pin:',pin,'\nseconds:',round(time.perf_counter()-t,3),'\nCOLLATZ: OPEN')

def verify(path,pin):
    data=ram.strict(pathlib.Path(path).read_bytes());rows,actual=ram.unchain(data['ledger']);require(actual==pin==data['pin'],'pin mismatch')
    require(verify_payload(rows),'replay failed');print('PASS: ledger, independent recurrence, exhaustive controls, finite induction, obstruction. COLLATZ: OPEN')

def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='cmd',required=True)
    r=sp.add_parser('run');r.add_argument('--depth',type=int,default=4096);r.add_argument('--limit',type=int,default=1000000);r.add_argument('--out',default='collatz_omega_evidence.json')
    r=sp.add_parser('verify');r.add_argument('file');r.add_argument('--pin',required=True);a=p.parse_args()
    if a.cmd=='run':require(1<=a.depth<=4096 and 1<=a.limit<=10000000,'resource policy');run(a.depth,a.limit,a.out)
    else:verify(a.file,a.pin)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Persistent_Descent.py
FILES['CornfieldLabs_Collatz_Persistent_Descent.py'] = r'''#!/usr/bin/env python3
"""Collatz Omega Phi: Persistent Descent. Exact bidirectional certificates.
Uses Ramanujan Protocol ledger helpers and original Collatz Omega map.
Standard library only. Collatz remains OPEN.
"""
import argparse, collections, json, pathlib, time
from fractions import Fraction
import CornfieldLabs_Ramanujan_Protocol as ram
import CornfieldLabs_Collatz_Omega as omega
LEVELS=(8,16,32,64,128,256,512,1024,2048)

def require(ok,msg):
    if not ok: raise ValueError(msg)

def survey(depth,bridge):
    p={(0,r):(1,0) for r in range(3) if not bridge or r!=2}
    powers=[3**i for i in range(depth+1)];bound=0;rows=[]
    for k in range(1,depth+1):
        d=1<<k;q={};removed=0
        for (o,r),(count,b) in p.items():
            for e in (0,1):
                j=o+e;rr=2 if e else (-r)%3;bb=(1+2*e)*b+e*(d//2);a=powers[j]
                if a<d:bound=max(bound,bb//(d-a));removed+=count
                elif bridge and rr==2 and 2*a<3*d:bound=max(bound,(2*bb-d)//(3*d-2*a));removed+=count
                else:
                    c,z=q.get((j,rr),(0,0));q[j,rr]=c+count,max(z,bb)
        require(sum(c for c,b in q.values())+removed==2*sum(c for c,b in p.values()),'partition')
        p=q
        if k in LEVELS or k==depth:rows.append(dict(depth=k,survivors=sum(c for c,b in p.values()),classes=3*d,threshold=bound,states=len(p)))
    return rows

def gather(depth,bridge):
    # Separate destination-based recurrence.
    p={(0,r):(1,0) for r in range(3) if not bridge or r!=2}
    powers=[3**i for i in range(depth+1)];bound=0;rows=[]
    for k in range(1,depth+1):
        d=1<<k;q={}
        for j in range(k+1):
            for r in range(3):
                entries=[]
                if (j,(-r)%3) in p:entries.append(p[j,(-r)%3])
                if j and r==2:
                    for s in range(3):
                        if (j-1,s) in p:
                            c,b=p[j-1,s];entries.append((c,3*b+d//2))
                if not entries:continue
                c=sum(x for x,b in entries);b=max(b for x,b in entries);a=powers[j]
                if a<d:bound=max(bound,b//(d-a))
                elif bridge and r==2 and a*2<d*3:bound=max(bound,(2*b-d)//(3*d-2*a))
                else:q[j,r]=c,b
        p=q
        if k in LEVELS or k==depth:rows.append(dict(depth=k,survivors=sum(c for c,b in p.values()),classes=3*d,threshold=bound,states=len(p)))
    return rows

def brute_classes(k,bridge):
    survivors=0;bound=0
    for n in range(3*(1<<k)):
        if bridge and n%3==2:continue
        x=n;a=1;b=0;d=1
        for _ in range(k):
            e=x&1;x=omega.T(x);a*=1+2*e;b=(1+2*e)*b+e*d;d*=2
            require(a*n+b==d*x,'affine orbit')
            if a<d:bound=max(bound,b//(d-a));break
            if bridge and x%3==2 and 2*a<3*d:bound=max(bound,(2*b-d)//(3*d-2*a));break
        else:survivors+=1
    return survivors,bound

def cover(limit,bridge,cap=10000):
    # State: least start, start stride, count, current image, image stride, depth.
    stack=[];stats=collections.Counter();max_depth=0
    for r in range(3):
        lo=2+(r-2)%3
        if lo<=limit:stack.append((lo,3,(limit-lo)//3+1,lo,3,0))
    while stack:
        lo,m,count,x,a,k=stack.pop();stats['nodes']+=1;max_depth=max(max_depth,k)
        hi=lo+m*(count-1);z=x+a*(count-1)
        if x<lo and z<hi:kind='forward'
        elif bridge and x%3==2 and a%3==0 and 2*x-1<3*lo and 2*z-1<3*hi:kind='bridge'
        else:kind=None
        if kind:
            stats[kind+'_starts']+=count;stats[kind+'_leaves']+=1;continue
        require(k<cap,'depth cap reached: unresolved')
        for bit in (0,1):
            if bit>=count:continue
            y=x+bit*a;e=y&1
            stack.append((lo+bit*m,2*m,(count-bit+1)//2,omega.T(y),a*(1+2*e),k+1))
    require(stats['forward_starts']+stats['bridge_starts']==limit-1,'coverage partition')
    return dict(limit=limit,bridge=bridge,max_depth=max_depth,**stats)

def independent_cover(limit,bridge,cap=10000):
    # Independent full-affine residue reconstruction.
    stack=[(r,1,0,0) for r in range(3)];stats=collections.Counter();max_depth=0
    while stack:
        r,a,b,k=stack.pop();d=1<<k;m=3*d
        lo=2+(r-2)%m
        if lo>limit:continue
        count=(limit-lo)//m+1;hi=lo+(count-1)*m
        stats['nodes']+=1;max_depth=max(max_depth,k)
        x=a*lo+b;z=a*hi+b
        require(x%d==z%d==0,'noninteger affine endpoints')
        if x<d*lo and z<d*hi:kind='forward'
        elif bridge and (x//d)%3==2 and 2*x-d<3*d*lo and 2*z-d<3*d*hi:kind='bridge'
        else:kind=None
        if kind:
            stats[kind+'_starts']+=count;stats[kind+'_leaves']+=1;continue
        require(k<cap,'independent depth cap reached')
        for s in (r,r+m):
            v=(a*s+b)//d;e=v&1
            stack.append((s,a*(1+2*e),b*(1+2*e)+e*d,k+1))
    require(stats['forward_starts']+stats['bridge_starts']==limit-1,'independent coverage')
    return dict(limit=limit,bridge=bridge,max_depth=max_depth,**stats)

def barriers():
    out=[]
    for k in (8,32,128,512,1024):
        n=(1<<k)-1
        while n%3:n+=1<<k
        x=n
        for j in range(k+1):
            require(x>=n,'forward barrier')
            require(x%3!=2 or (2*x-1)//3>=n,'bridge barrier')
            if j<k:require(x&1,'odd barrier');x=omega.T(x)
        out.append(dict(k=k,n=n,end=x))
    return out

def source_hashes():
    return {pathlib.Path(m.__file__).name:ram.sha(pathlib.Path(m.__file__).read_bytes()) for m in (ram,omega)}|{pathlib.Path(__file__).name:ram.sha(pathlib.Path(__file__).read_bytes())}

def verify_rows(rows):
    plan,base,new,covers,control=rows
    require(plan['sources']==source_hashes(),'source mismatch')
    depth=plan['depth'];limit=plan['limit'];require(1<=depth<=2048 and 2<=limit<=2**25,'resource policy')
    require(gather(depth,False)==base and gather(depth,True)==new,'independent recurrence mismatch')
    for k in range(1,min(10,depth)+1):
        for bridge in (False,True):
            s=survey(k,bridge)[-1];require(brute_classes(k,bridge)==(s['survivors'],s['threshold']),'brute residue mismatch')
    require(covers==[independent_cover(limit,b) for b in (False,True)],'independent interval mismatch')
    require(limit>=max(base[-1]['threshold'],new[-1]['threshold']),'finite threshold not covered')
    require(control==barriers(),'barrier mismatch')
    return True

def run(depth,limit,out):
    t=time.perf_counter();plan=dict(depth=depth,limit=limit,sources=source_hashes(),status='OPEN')
    base=survey(depth,False);new=survey(depth,True)
    print('depth | forward survivors | bidirectional survivors | survivor ratio',flush=True)
    for a,b in zip(base,new):
        print(a['depth'],f"{float(Fraction(a['survivors'],a['classes'])):.12e}",f"{float(Fraction(b['survivors'],b['classes'])):.12e}",f"{float(Fraction(b['survivors'],a['survivors'])):.8f}",flush=True)
    covers=[cover(limit,b) for b in (False,True)];print('coverage',json.dumps(covers),flush=True)
    rows=[plan,base,new,covers,barriers()];require(verify_rows(rows),'replay failed')
    ledger,pin=ram.chain(rows);pathlib.Path(out).write_bytes(ram.canonical(dict(ledger=ledger,pin=pin)))
    print('PASS independent recurrence, exhaustive residue controls, independent interval coverage, barriers')
    print('pin',pin,'seconds',round(time.perf_counter()-t,3),'COLLATZ OPEN')

def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='cmd',required=True)
    r=sp.add_parser('run');r.add_argument('--depth',type=int,default=1024);r.add_argument('--limit',type=int,default=2**24);r.add_argument('--out',default='COLLATZ_PERSISTENT_EVIDENCE.json')
    r=sp.add_parser('verify');r.add_argument('file');r.add_argument('--pin',required=True);a=p.parse_args()
    if a.cmd=='run':
        require(1<=a.depth<=2048 and 2<=a.limit<=2**25,'resource policy');run(a.depth,a.limit,a.out)
    else:
        d=ram.strict(pathlib.Path(a.file).read_bytes());rows,pin=ram.unchain(d['ledger']);require(pin==d['pin']==a.pin,'pin mismatch');verify_rows(rows);print('PASS: exact replay. COLLATZ OPEN')
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Collective_Convergence.py
FILES['CornfieldLabs_Collatz_Collective_Convergence.py'] = r'''#!/usr/bin/env python3
"""CornfieldLabs Collatz Omega — Collective Convergence.
Research extension of the Ramanujan Protocol. Collatz remains OPEN.
Exact finite two-sided joining certificates and a fixed-horizon obstruction.
Standard library only; original modules and archives are not modified.
"""
import argparse
from collections import deque
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import time


def require(ok, message):
    if not ok:
        raise ValueError(message)


def T(n):
    return (3*n+1)//2 if n & 1 else n//2


def orbit(n, j):
    out = [n]
    for _ in range(j):
        out.append(T(out[-1]))
    return out


def inverse(x):
    yield 2*x, 'E'
    if x % 3 == 2:
        yield (2*x-1)//3, 'O'


def witness(n, xs, k):
    # BFS per meeting point; no claim that finite failure implies divergence.
    for j,x in enumerate(xs):
        queue = deque([(x, '')]); seen = {x}
        while queue:
            y,w = queue.popleft()
            if y < n:
                return dict(n=n,m=y,j=j,k=len(w),inverse_word=w)
            if len(w) == k:
                continue
            for z,e in inverse(y):
                if z not in seen:
                    seen.add(z); queue.append((z,w+e))
    return None


def check(w):
    # Independent checker: forward iteration only, not inverse search.
    n,m,j,k = (w[s] for s in ('n','m','j','k'))
    if not all(type(x) is int for x in (n,m,j,k)) or not (0<m<n and j>=0 and k>=0):
        return False
    if len(w['inverse_word']) != k or any(c not in 'EO' for c in w['inverse_word']):
        return False
    a,b=n,m
    for _ in range(j): a=T(a)
    for e in reversed(w['inverse_word']):
        if (b&1) != (e=='O'): return False
        b=T(b)
    return a==b


@lru_cache(maxsize=250000)
def minimum(x,k):
    # Separate destination recursion: minimum among all <=k predecessors.
    if k==0: return x
    a=min(x,minimum(2*x,k-1))
    if x%3==2: a=min(a,minimum((2*x-1)//3,k-1))
    return a


def barrier(J,K):
    # CRT: first J forward steps odd, starting integer divisible by 3^K.
    d=1<<J; q=3**K
    n=q*((-pow(q,-1,d))%d)
    if n<=1: n+=q*d
    require(n%q==0 and (n+1)%d==0,'CRT mismatch')
    xs=orbit(n,J)
    require(all(xs[j]==3**j*((n+1)//(1<<j))-1 for j in range(J+1)),'odd prefix mismatch')
    require(all(minimum(x,K)>=n for x in xs),'barrier failed')
    return dict(J=J,K=K,n=str(n),last=str(xs[-1]))


def symbolic_controls():
    # At n=0 the all-odd prefix has dyadic value y=(3/2)^j-1.
    # Inverse paths with legal 3-adic congruence preserve y>=0, a>=y+1.
    count=0
    for j in range(13):
        a=Fraction(3,2)**j; states={(a-1,a)}
        for l in range(19):
            for y,s in states:
                require(y>=0 and s>=y+1,'symbolic invariant')
                require(l<j or y.denominator==1,'integrality after j inverses')
                count+=1
            nxt=set()
            for y,s in states:
                nxt.add((2*y,2*s))
                if y.numerator*pow(y.denominator,-1,3)%3==2:
                    nxt.add(((2*y-1)/3,2*s/3))
            states=nxt
    return count


def run(limit,J,K):
    require(2<=limit<=1000000 and 0<=J<=128 and 1<=K<=12,'finite resource policy')
    t=time.perf_counter(); stats=dict(forward=0,single_bridge=0,collective=0,additional=0,unresolved=0,verified_join_witnesses=0)
    samples=[]; unresolved=[]
    for n in range(2,limit+1):
        xs=orbit(n,J)
        forward=any(x<n for x in xs)
        bridge=forward or any(x%3==2 and (2*x-1)//3<n for x in xs)
        if forward:
            w=dict(n=n,m=next(x for x in xs if x<n),j=next(j for j,x in enumerate(xs) if x<n),k=0,inverse_word='')
        elif bridge:
            j,x=next((j,x) for j,x in enumerate(xs) if x%3==2 and (2*x-1)//3<n)
            w=dict(n=n,m=(2*x-1)//3,j=j,k=1,inverse_word='O')
        else:
            w=witness(n,xs,K)
            oracle=any(minimum(x,K)<n for x in xs)
            require((w is not None)==oracle,'BFS/recurrence disagreement')
        stats['forward']+=forward;stats['single_bridge']+=bridge;stats['collective']+=w is not None
        if w is not None:
            require(check(w),'independent forward replay rejected')
            stats['verified_join_witnesses']+=1
            if not bridge:
                stats['additional']+=1
                if len(samples)<10: samples.append(w)
        else:
            stats['unresolved']+=1
            if len(unresolved)<10:unresolved.append(n)
    require(stats['collective']+stats['unresolved']==limit-1,'coverage count')
    # A separate exact family: EOO inverse word gives (8n-5)/9 for n=4 mod 9.
    family=0
    for n in range(4,limit+1,9):
        require(check(dict(n=n,m=(8*n-5)//9,j=0,k=3,inverse_word='EOO')),'EOO family')
        family+=1
    barriers=[barrier(j,k) for j in (4,8,16,32,64,128) for k in (1,4,8,12)]
    symbolic=symbolic_controls()
    return dict(status='OPEN',limit=limit,forward_horizon=J,inverse_horizon=K,counts=stats,sample_new_witnesses=samples,first_unresolved=unresolved,EOO_family_checks=family,barrier_examples=barriers,symbolic_state_checks=symbolic,seconds=round(time.perf_counter()-t,4))


def canonical(obj): return (json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--limit',type=int,default=100000);p.add_argument('--forward',type=int,default=12);p.add_argument('--inverse',type=int,default=8);p.add_argument('--out',type=Path);p.add_argument('--verify',type=Path);p.add_argument('--pin');a=p.parse_args()
    if a.verify:
        data=a.verify.read_bytes();require(a.pin and hashlib.sha256(data).hexdigest()==a.pin,'pin mismatch')
        old=json.loads(data);require(old['source_sha256']==hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'source mismatch')
        r=run(old['limit'],old['forward_horizon'],old['inverse_horizon']);r['source_sha256']=old['source_sha256'];r.pop('seconds');old.pop('seconds');require(r==old,'replay mismatch');print('PASS: finite evidence replay; Collatz OPEN');return
    r=run(a.limit,a.forward,a.inverse);r['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();data=canonical(r)
    if a.out:
        with a.out.open('xb') as f:f.write(data)
    print(json.dumps(r,indent=2));print('Evidence SHA-256:',hashlib.sha256(data).hexdigest())

if __name__=='__main__': main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Recursive_Closure.py
FILES['CornfieldLabs_Collatz_Recursive_Closure.py'] = r'''#!/usr/bin/env python3
"""Collatz Omega Xi — Recursive Arithmetic Closure (research extension).
Exact infinite arithmetic-progression certificates, finite modular audits,
and an unbounded (semidecision) joining search. Universal termination OPEN.
No external dependencies. Does not modify earlier CornfieldLabs files.
"""
import argparse, collections, hashlib, json, time
from pathlib import Path


def T(n): return (3*n+1)//2 if n&1 else n//2


def require(ok, msg):
    if not ok: raise ValueError(msg)


def produce(n, M, J, K):
    """Each state (x,s) denotes x+s*t for t>=0. Returns a witness word
    valid on the entire starting progression n+M*t, not just samples."""
    x,s=n,M; forward=[]
    for j in range(J+1):
        if x<n and s<=M: return j,''
        forward.append((x,s))
        if j<J:
            require(s%2==0,'nonuniform parity')
            e=x&1; x=T(x); s=s*(1+2*e)//2
    for j,(x,s) in enumerate(forward):
        todo=[(x,s,'')]
        while todo:
            y,a,w=todo.pop()
            if y<n and a<=M: return j,w
            if len(w)==K: continue
            todo.append((2*y,2*a,w+'E'))
            if a%3==0 and y%3==2:
                todo.append(((2*y-1)//3,2*a//3,w+'O'))
    return None


def verify(n,M,j,w):
    """Independent integer affine-composition checker; no search code.
    Verify uniform parity/valid inverse branches and endpoint inequalities.
    The map of the progression is (A*N+B)/D, with D>0."""
    if not (type(n) is type(M) is type(j) is int and n>=2 and M>0 and j>=0 and isinstance(w,str)): return False
    A,B,D=1,0,1
    for _ in range(j):
        p=A*n+B
        if p%D or A*M%(2*D): return False
        e=(p//D)%2
        A,B,D=(3*A,3*B+D,2*D) if e else (A,B,2*D)
    for c in w:
        if c=='E': A,B=2*A,2*B
        elif c=='O':
            if (A*n+B-2*D)%(3*D) or A*M%(3*D): return False
            A,B,D=2*A,2*B-D,3*D
        else: return False
    p=A*n+B
    return p%D==0 and A*M%D==0 and 0<p<D*n and A<=D


def sieve(J,K):
    require(J>=0 and K>=0,'negative horizon')
    M=2**J*3**K; counts=collections.Counter(); h=hashlib.sha256(); sample=[]; survivors=[]
    t0=time.perf_counter()
    for r in range(M):
        n=r if r>=2 else r+M
        # For M=1, n=1+M or 2 gives the least representative >=2.
        if n<2: n+=M
        w=produce(n,M,J,K)
        if w is None:
            counts['unresolved']+=1
            if len(survivors)<12: survivors.append(r)
        else:
            require(verify(n,M,*w),'certificate failed independent replay')
            kind='forward' if not w[1] else 'single_inverse' if w[1]=='O' else 'collective'
            counts[kind]+=1
            if kind=='collective' and len(sample)<8: sample.append([n,M,*w])
        h.update(json.dumps([r,w],separators=(',',':')).encode()+b'\n')
    require(sum(counts.values())==M,'partition mismatch')
    return dict(J=J,K=K,modulus=M,counts=dict(counts),covered=M-counts['unresolved'],
                unresolved_fraction=counts['unresolved']/M,first_unresolved_residues=survivors,
                example_certificates=sample,certificate_stream_sha256=h.hexdigest(),seconds=round(time.perf_counter()-t0,4))


def adaptive(n):
    """No artificial depth cap. Dovetail forward and inverse horizons.
    If a smaller joining point exists, eventually return a certificate.
    Nontermination is possible if Collatz is false. No termination claim."""
    require(n>=2,'start must exceed 1')
    level=0
    while True:
        J=1<<level; K=level
        # Search actual integer values; no slope filter is imposed here.
        xs=[n]
        for _ in range(J): xs.append(T(xs[-1]))
        for j,x in enumerate(xs):
            if x<n: return dict(n=n,m=x,j=j,k=0,word='')
        for j,x in enumerate(xs):
            todo=[(x,'')]
            while todo:
                y,w=todo.pop()
                if y<n:
                    z=y
                    for _ in w: z=T(z)
                    require(z==x,'joining replay failed')
                    return dict(n=n,m=y,j=j,k=len(w),word=w)
                if len(w)==K: continue
                todo.append((2*y,w+'E'))
                if y%3==2:todo.append(((2*y-1)//3,w+'O'))
        level+=1


def main():
    p=argparse.ArgumentParser(description=__doc__); s=p.add_subparsers(dest='cmd',required=True)
    a=s.add_parser('audit');a.add_argument('--out',type=Path)
    a=s.add_parser('sieve');a.add_argument('J',type=int);a.add_argument('K',type=int);a.add_argument('--out',type=Path)
    a=s.add_parser('join');a.add_argument('n',type=int)
    a=p.parse_args()
    if a.cmd=='join': result=adaptive(a.n)
    elif a.cmd=='sieve': result=sieve(a.J,a.K)
    else:
        result={'status':'OPEN','runs':[sieve(j,k) for j,k in [(4,2),(8,3),(10,4),(12,5)]]}
        require(verify(95,128,7,'OEOOO'),'compressed progression failed')
        require(not verify(95,128,7,'OEOOE'),'altered certificate accepted')
        result['compressed_progression']={'n':'128*t+95','m':'96*t+71','meeting':'243*t+182','j':7,'k':5,'word':'OEOOO'}
        result['adaptive_examples']=[adaptive(n) for n in (27,63,91,626331)]
        result['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    text=json.dumps(result,indent=2)+'\n'
    if getattr(a,'out',None):
        with a.out.open('x') as f:f.write(text)
    print(text,end='')

if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Arithmetic_Extinction.py
FILES['CornfieldLabs_Collatz_Arithmetic_Extinction.py'] = r'''#!/usr/bin/env python3
"""Collatz Omega Delta | Arithmetic Extinction.
An exact finite residue sieve and infinite periodic-block exclusion theorem.
No universal Collatz proof is claimed. Python standard library only.
Uses Ramanujan's evidence-chain functions; previous research is unchanged.
"""
import argparse, hashlib, itertools, json, math, random, time
from fractions import Fraction
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain


def need(ok, msg):
    if not ok: raise ValueError(msg)


def T(n): return (3*n+1)//2 if n&1 else n//2


def affine(word):
    A,B,D=1,0,1
    for e in word:
        need(e in '01','invalid parity word')
        if e=='1': A,B=3*A,3*B+D
        D*=2
    return A,B,D


def residue(word):
    A,B,D=affine(word)
    return (-B*pow(A,-1,D))%D


def valuation(x):
    x=abs(x)
    return (x&-x).bit_length()-1 if x else None


def repetitions(n,word):
    """Exact number of complete initial repetitions; None means infinite."""
    need(type(n) is int and n>0 and len(word)>0,'positive n and nonempty word required')
    A,B,D=affine(word); v=valuation((A-D)*n+B)
    return None if v is None else v//len(word)


def simulate_repetitions(n,word,cap=256):
    x=n
    for r in range(cap):
        for e in word:
            if (x&1)!=int(e): return r
            x=T(x)
        if x==n:return None
    raise ValueError('test cap reached without mismatch or cycle')


def descent(n,limit=100000):
    x=n
    for j in range(1,limit+1):
        x=T(x)
        if x<n:return j,x
    return None


def sieve(depth):
    """Classify first coefficient crossings exactly; keep finite exceptions.
    Depth is a resource setting, not a universal stopping-time claim."""
    need(1<=depth<=30,'sieve depth must be 1..30')
    crossings=[0]*(depth+1); leaves=0; exceptional=set(); checks=0
    # State (k,A,B,r), r is the unique residue mod 2^k for the parity prefix.
    todo=[(0,1,0,0)]
    while todo:
        k,A,B,r=todo.pop();D=1<<k
        if A<D:
            crossings[k]+=1
            # T^k(n)>=n iff n<=B/(D-A). These are the only exceptions.
            U=B//(D-A); n=r
            if n<2:n+=((2-n+D-1)//D)*D
            for x in range(n,U+1,D):
                z=x
                for _ in range(k):z=T(z)
                need(z==(A*x+B)//D and z>=x,'finite exception mismatch')
                exceptional.add(x);checks+=1
            continue
        if k==depth:leaves+=1;continue
        endpoint=(A*r+B)//D
        need((A*r+B)%D==0,'nonintegral residue')
        for e in (0,1):
            bit=e^(endpoint&1);rr=r+bit*D
            aa,bb=(3*A,3*B+D) if e else (A,B)
            todo.append((k+1,aa,bb,rr))
    weight=sum(crossings[k]*(1<<(depth-k)) for k in range(1,depth+1))
    need(weight+leaves==1<<depth,'partition mismatch')
    results={str(n):descent(n) for n in sorted(exceptional)}
    unresolved=[n for n in results if results[n] is None]
    return dict(depth=depth,total_classes=1<<depth,coefficient_survivors=leaves,coefficient_covered_classes=weight,first_crossings=crossings,finite_exception_checks=checks,finite_exceptions=results,unresolved_finite_exceptions=unresolved,survivor_fraction=leaves/(1<<depth))


def count_dp(depth):
    states={0:1};crossings=[0]*(depth+1)
    for k in range(1,depth+1):
        new={}
        for o,c in states.items():
            for q in (o,o+1):
                if 3**q < 1<<k:crossings[k]+=c
                else:new[q]=new.get(q,0)+c
        states=new
    return sum(states.values()),crossings


def long_runs(levels=6):
    """Nested expanding paths; exact integer lower bounds, not random sampling."""
    word='';rows=[]
    for i in range(levels):
        w='110' if i%2==0 else '111';r=4**i;s=len(word);p=len(w)
        A0,B0,D0=affine(word);A,B,D=affine(w)
        exact_den=(A-D)*A0;exact_num=(1<<(p*r+s))-(A-D)*B0-B*D0
        exact_lower=max(1,(exact_num+exact_den-1)//exact_den)
        word+=w*r
        # 2^(pr) <= (3^p-2^p)*(n+1)*(3/2)^s.
        den=(3**p-2**p)*3**s;num=1<<(p*r+s)
        lower=(num+den-1)//den-1
        a=residue(word);need(a>0 and a>=lower and a>=exact_lower,'lower bound violated')
        x=a
        for e in word:
            need(x&1==int(e),'residue word mismatch');x=T(x)
        rows.append(dict(index=i,block=w,repeats=r,prior_steps=s,prefix_length=len(word),minimum_seed_lower_bound_bits=max(0,lower.bit_length()),least_residue_bits=a.bit_length(),exact_prefix_lower_bound_bits=exact_lower.bit_length(),coarse_exclusion_margin=p*r-s-2*p))
    return rows


def audit(depth=28):
    start=time.perf_counter();counts={};rng=random.Random(20261203)
    c=0
    for p in range(1,9):
        for bits in itertools.product('01',repeat=p):
            w=''.join(bits)
            for n in range(1,129):
                need(repetitions(n,w)==simulate_repetitions(n,w),'block repetition mismatch');c+=1
    counts['all_word_repetition_checks']=c
    c=0
    for n in range(1,4097):
        x=n;bits=[]
        for _ in range(32):bits.append(str(x&1));x=T(x)
        for p in range(1,33):
            w=''.join(bits[:p]);need(repetitions(n,w)==simulate_repetitions(n,w),'prefix repetition mismatch');c+=1
    counts['actual_prefix_repetition_checks']=c
    c=0
    for p in range(1,13):
        for bits in itertools.product('01',repeat=p):
            w=''.join(bits);A,B,D=affine(w);q=Fraction(B,D-A);x=q
            for e in w:
                need(x.denominator%2==1 and x.numerator%2==int(e),'periodic rational branch mismatch')
                x=(3*x+1)/2 if e=='1' else x/2
            need(x==q,'periodic rational fixed point mismatch');c+=1
            if A>D:need(q<0,'positive expanding periodic fixed point')
    counts['periodic_rational_checks']=c
    results=sieve(depth);a,b=count_dp(depth);need(a==results['coefficient_survivors'] and b==results['first_crossings'],'independent count mismatch')
    # Independent full enumeration of small residue spaces.
    small=0
    for k in range(1,13):
        a,b=count_dp(k);actual=0
        for n in range(1<<k):
            x=n;A=1;ok=True
            for j in range(1,k+1):
                if x&1:A*=3
                x=T(x)
                if A<1<<j:ok=False;break
            actual+=ok;small+=1
        need(actual==a,'small residue enumeration mismatch')
    counts['small_residue_checks']=small
    runs=long_runs();counts['nested_expanding_prefix_checks']=len(runs)
    rows=[dict(kind='audits',counts=counts),dict(kind='sieve',**results),dict(kind='long_runs',rows=runs)]
    ledger,pin=chain(rows);restored,tip=unchain(ledger);need(restored==rows and tip==pin,'ledger mismatch')
    altered=json.loads(json.dumps(ledger));altered[0]['payload']['counts']['small_residue_checks']+=1
    try:unchain(altered)
    except ValueError:pass
    else:raise ValueError('tampering accepted')
    return dict(status='OPEN',counts=counts,sieve=results,long_runs=runs,ledger=ledger,ledger_tip=pin,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),seconds=round(time.perf_counter()-start,3))


def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True)
    a=s.add_parser('audit');a.add_argument('--depth',type=int,default=28);a.add_argument('--out',type=Path)
    r=s.add_parser('repeat');r.add_argument('n',type=int);r.add_argument('word')
    v=s.add_parser('verify');v.add_argument('record',type=Path);v.add_argument('--pin',required=True)
    o=p.parse_args()
    if o.cmd=='repeat': result=dict(n=o.n,word=o.word,complete_repetitions=repetitions(o.n,o.word))
    elif o.cmd=='verify':
        old=json.loads(o.record.read_text());rows,tip=unchain(old['ledger']);need(tip==o.pin,'external pin mismatch')
        new=audit(old['sieve']['depth']);need(new['ledger']==old['ledger'],'mathematical replay mismatch');result=dict(verified=True,ledger_tip=tip,status='OPEN')
    else:result=audit(o.depth)
    text=json.dumps(result,indent=2)+'\n'
    if getattr(o,'out',None):
        with o.out.open('x') as f:f.write(text)
    print(text,end='')

if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Arithmetic_Rigidity.py
FILES['CornfieldLabs_Collatz_Arithmetic_Rigidity.py'] = r'''#!/usr/bin/env python3
"""Collatz Omega Sigma | Arithmetic Rigidity.
Exact finite checks for nonrepeating trajectories and positive cycle bounds.
Uses the Ramanujan Protocol ledger. The universal conjecture remains OPEN.
Python standard library only. No solver or external computation invoked.
"""
import argparse, collections, hashlib, json, math, time
from fractions import Fraction as Q
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain


def need(ok, message):
    if not ok: raise ValueError(message)


def T(n): return (3*n+1)//2 if n&1 else n//2


def affine(word):
    a,b,d=1,0,1
    for bit in word:
        if bit: a,b=3*a,3*b+d
        d*=2
    return a,b,d


def log_bounds(x, terms=100):
    """Strict rational lower/upper bounds for log(x), x>1.
    atanh series, with an explicit geometric upper bound on the tail.
    """
    need(x>1 and terms>=1,'invalid log parameters')
    t=Q(x-1,x+1); p=t; s=Q(0)
    for j in range(terms):
        s+=2*p/(2*j+1); p*=t*t
    return s,s+2*p/((2*terms+1)*(1-t*t))


def interval(M):
    """Outer interval for p/o of a positive cycle with minimum >= M.
    Consecutive odd steps sharpen the simple product bound.
    """
    need(type(M) is int and M>=2,'minimum must be >=2')
    l2,u2=log_bounds(2);l3,u3=log_bounds(3)
    d=Q(1,9*M)
    return l3/u2,(u3+d)/(l2-d)


def farey_search(lo,hi):
    """Find adjacent rational bounds surrounding (lo,hi), with their
    mediant inside. All interior fractions have denominator >= b+d.
    Accelerated Stern-Brocot descent; all arithmetic is rational.
    """
    need(0<lo<hi,'invalid interval')
    a,b,c,d=0,1,1,0
    while True:
        p,q=a+c,b+d; m=Q(p,q)
        if lo<m<hi:return a,b,c,d,p,q
        if m<=lo:
            k=(lo*b-a)//(c-lo*d);need(k>=1,'left update');a+=k*c;b+=k*d
        else:
            k=(c-hi*d)//(hi*b-a);need(k>=1,'right update');c+=k*a;d+=k*b


def cycle_certificate(M):
    lo,hi=interval(M);a,b,c,d,p,q=farey_search(lo,hi)
    return dict(minimum=M,left=[a,b],right=[c,d],mediant=[p,q],minimum_odd_steps=q,
                minimum_total_shortcut_steps=p)


def check_cycle(cert):
    """Checker does not rerun Stern-Brocot search. Verify only its witness."""
    lo,hi=interval(cert['minimum']);a,b=cert['left'];c,d=cert['right'];p,q=cert['mediant']
    return (b>0 and d>0 and b*c-a*d==1 and Q(a,b)<=lo<hi<=Q(c,d)
            and p==a+c and q==b+d and lo<Q(p,q)<hi
            and q==cert['minimum_odd_steps'] and p==cert['minimum_total_shortcut_steps'])


def minimum_odds(n,N):
    """Necessary odd count for N distinct steps with no odd state 1.
    Product bound: x_N^6 <= n^6 (3^s/2^N)^6 (s+1).
    x_N>=1, so binary search the smallest feasible s using integers.
    """
    need(n>=2 and N>=0,'bad prefix parameters')
    lo,hi=0,N;target=1<<(6*N);base=n**6
    while lo<hi:
        s=(lo+hi)//2
        if base*3**(6*s)*(s+1)>=target:hi=s
        else:lo=s+1
    return lo


def binomial_tail(L,k):return sum(math.comb(L,j) for j in range(k,L+1))


def high_window_lower(N,L,k,s):
    W=N-L+1
    return max(0,(L*s-L*(L-1)-W*(k-1)+(L-k))//(L-k+1))


def finite_necessity(n,N,M,L,k):
    """If N+1 distinct positive states (no 1 among first N) exist and
    their maximum is <=M, their high-parity window counts must obey this.
    A false feasible flag rules out that hypothetical bound, not the seed.
    """
    need(n>=2 and N>=1 and M>=n and 1<=k<=L<=N,'invalid finite parameters')
    s=minimum_odds(n,N);low=high_window_lower(N,L,k,s)
    upper=((M+(1<<L)-1)//(1<<L))*binomial_tail(L,k)
    return dict(N=N,maximum_bound=M,window=L,threshold=k,minimum_odds=s,
                high_windows_lower=low,high_windows_upper=upper,
                feasible=(M>=N+1 and low<=upper))


def balanced_word(N):
    """Exact bits with partial odd count ceil(j log_3 2), no floats."""
    a,d=1,1;out=[]
    for _ in range(N):
        d*=2;bit=int(a<d);a*=3**bit;out.append(bit)
        need(d<=a<3*d,'balance error')
    return out


def small_descent(limit):
    """Strong induction: find an actual descent for every 2<=n<=limit."""
    longest=0;seed=0
    for n in range(2,limit+1):
        x=n
        for j in range(1,10001):
            x=T(x)
            if x<n:break
        else:raise ValueError('descent audit unresolved: '+str(n))
        if j>longest:longest,seed=j,n
    return dict(limit=limit,verified=limit-1,largest_first_descent=longest,seed=seed)


def exhaustive_cycles(depth):
    """All binary parity words through depth; enumerate exact fixed points.
    Verify candidates by direct integer iteration and compare affine B
    against independent closed sum on words through length 12.
    """
    counts=collections.Counter();positive=set()
    for p in range(1,depth+1):
        for w in range(1<<p):
            bits=[(w>>j)&1 for j in range(p)];a,b,d=affine(bits);counts['words']+=1
            if p<=12:
                s=sum(bits);o=0;other=0
                for j,e in enumerate(bits):
                    if e:o+=1;other+=(1<<j)*3**(s-o)
                need(b==other,'closed affine sum mismatch');counts['affine_checks']+=1
            den=d-a
            if den<=0 or b==0 or b%den:continue
            x=b//den;n=x
            for e in bits:
                need(x&1==e,'fixed point parity mismatch');x=T(x)
            need(x==n,'fixed point iteration mismatch')
            positive.add(n);counts['positive_periodic_words']+=1
    need(positive=={1,2},'unexpected positive cycle candidate')
    return dict(depth=depth,counts=dict(counts),positive_cycle_members=sorted(positive))


def audit(limit=1000000,depth=18):
    start=time.perf_counter();counts=collections.Counter();local=small_descent(limit)
    certs=[cycle_certificate(limit+1),cycle_certificate(1<<71)]
    need(all(check_cycle(c) for c in certs),'cycle witness failed')
    # Reject incorrect denominators, neighbor determinants and altered minimum.
    for c in certs:
        for name in ('minimum_odd_steps','minimum_total_shortcut_steps','mediant','left'):
            bad=json.loads(json.dumps(c))
            if isinstance(bad[name],list):bad[name][0]+=1
            else:bad[name]+=1
            need(not check_cycle(bad),'bad Farey witness accepted');counts['bad_cycle_witnesses_rejected']+=1
    # Check the parity bijection directly, and exact binomial tails independently.
    for L in range(1,13):
        hist=collections.Counter();seen=set()
        for n in range(1<<L):
            x=n;w=0
            for j in range(L):w|=(x&1)<<j;x=T(x)
            seen.add(w);hist[w.bit_count()]+=1;counts['residue_checks']+=1
        need(len(seen)==1<<L,'parity bijection failure')
        for k in range(L+1):
            need(sum(v for j,v in hist.items() if j>=k)==binomial_tail(L,k),'tail mismatch');counts['binomial_tail_checks']+=1
    # Test finite necessity on actual distinct prefixes, before first 1.
    for n in range(2,10002):
        x=n;xs=[x];seen={x};s=0
        for _ in range(96):
            if x==1:break
            y=T(x)
            if y in seen:break
            s+=x&1;x=y;xs.append(x);seen.add(x)
        N=len(xs)-1
        if not N:continue
        M=max(xs);need(xs[-1]**6*(1<<(6*N))<=n**6*3**(6*s)*(s+1),'product bound failure')
        need(minimum_odds(n,N)<=s,'minimum odds failure');counts['product_and_odd_count_checks']+=1
        for L in (4,8,12,16,24,32):
            if L>N:continue
            k=(5*L+7)//8;hi=sum(sum(z&1 for z in xs[i:i+L])>=k for i in range(N-L+1))
            f=finite_necessity(n,N,M,L,k)
            need(f['feasible'] and f['high_windows_lower']<=hi<=f['high_windows_upper'],'window count failure');counts['window_bound_checks']+=1
    # Aperiodic, coefficient-surviving balanced path; check exact arithmetic.
    bits=balanced_word(4096);a,b,d=affine(bits);r=(-b*pow(a,-1,d))%d
    x=r
    for e in bits:
        need(x&1==e,'balanced residue mismatch');x=T(x);counts['balanced_prefix_checks']+=1
    balanced=dict(length=len(bits),odd_steps=sum(bits),least_residue_bits=r.bit_length(),
                  multiplier_between_one_and_three=True,universal_exclusion='Aperiodic bounded prefix multiplier contradicts distinctness.')
    # Synthetic impossible envelope: hypothetical long, nearly linear orbit.
    N=10**6;M=2*N;L=M.bit_length()-1;k=(5*L+7)//8
    envelope=finite_necessity(27,N,M,L,k)
    # The large finite test is deliberately kept separate; may or may not exclude.
    cycles=exhaustive_cycles(depth)
    rows=[dict(kind='local_descent',**local),dict(kind='cycle_bounds',certificates=certs),
          dict(kind='exhaustive_cycles',**cycles),dict(kind='audit_counts',counts=dict(counts)),
          dict(kind='balanced_path',**balanced),dict(kind='example_envelope',**envelope)]
    ledger,pin=chain(rows);restored,tip=unchain(ledger);need(restored==rows and tip==pin,'ledger failure')
    bad=json.loads(json.dumps(ledger));bad[1]['payload']['certificates'][0]['minimum_odd_steps']+=1
    try:unchain(bad)
    except ValueError:pass
    else:raise ValueError('tampered ledger accepted')
    return dict(status='OPEN',limit=limit,depth=depth,ledger=ledger,ledger_tip=pin,
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),seconds=round(time.perf_counter()-start,3))


def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True)
    a=s.add_parser('audit');a.add_argument('--limit',type=int,default=1000000);a.add_argument('--depth',type=int,default=18);a.add_argument('--out',type=Path)
    a=s.add_parser('cycle');a.add_argument('minimum',type=int)
    a=s.add_parser('window');a.add_argument('seed',type=int);a.add_argument('steps',type=int);a.add_argument('maximum',type=int);a.add_argument('length',type=int);a.add_argument('threshold',type=int)
    a=s.add_parser('verify');a.add_argument('record',type=Path);a.add_argument('--pin',required=True)
    o=p.parse_args()
    if o.cmd=='cycle':r=cycle_certificate(o.minimum);need(check_cycle(r),'bad certificate')
    elif o.cmd=='window':r=finite_necessity(o.seed,o.steps,o.maximum,o.length,o.threshold)
    elif o.cmd=='verify':
        old=json.loads(o.record.read_text());_,pin=unchain(old['ledger']);need(pin==o.pin,'external pin mismatch')
        new=audit(old['limit'],old['depth']);need(new['ledger']==old['ledger'],'replay mismatch');r=dict(verified=True,status='OPEN',ledger_tip=pin)
    else:
        need(2<=o.limit<=10000000 and 2<=o.depth<=22,'audit resource limits')
        r=audit(o.limit,o.depth)
    text=json.dumps(r,indent=2)+'\n'
    if getattr(o,'out',None):
        with o.out.open('x') as f:f.write(text)
    print(text,end='')

if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Spectral_Equilibrium.py
FILES['CornfieldLabs_Collatz_Spectral_Equilibrium.py'] = r'''#!/usr/bin/env python3
"""CornfieldLabs Collatz Omega Pi | Spectral Equilibrium.
Additive exact-arithmetic research experiment. Universal Collatz remains OPEN.
Uses the Ramanujan ledger and Sigma's rational logarithm/Farey routines.
Python standard library. No network or autonomous Agent GI invocation.
"""
import argparse, collections, json, math, random, time
from fractions import Fraction as Q
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain, hash_obj
from CornfieldLabs_Collatz_Arithmetic_Rigidity import log_bounds, farey_search, cycle_certificate

SCALE=10**12
VERSION='collatz-omega-pi-1'

def need(ok,msg):
    if not ok: raise ValueError(msg)

def odd_next(x):
    need(type(x) is int and x>0 and x%2==1,'positive odd input required')
    z=3*x+1; a=(z&-z).bit_length()-1
    return z>>a,a

def inv_mantissa(j):
    """Exactly 2^floor(log2(3^j))/3^j, including negative j."""
    a,b=(3**j,1) if j>=0 else (1,3**(-j))
    k=a.bit_length()-b.bit_length()
    if (a < b<<k if k>=0 else a<<(-k)<b):k-=1
    return (Q(1<<k) if k>=0 else Q(1,1<<(-k)))*Q(b,a)

def peak(L):
    need(type(L) is int and 1<=L<=8192,'window out of supported computational range')
    values=[inv_mantissa(j) for j in range(1-L,L)]
    s=sum(values[:L]);best=s;start=0
    for i in range(L,2*L-1):
        s+=values[i]-values[i-L]
        if s>best:best=s;start=i-L+1
    return best/L,L-1-start

def check_peak(L,upper,witness):
    """Independent mantissa recurrence and integer common-denominator sums.
    Check every possible discontinuity and the claimed maximizing index.
    The rounded upper bound must be the exact upward rounding of the peak.
    """
    need(1<=L<=8192 and 0<=witness<L,'invalid peak witness')
    pos=[Q(1)];neg=[Q(1)]
    for _ in range(L-1):
        a=pos[-1]*3
        while a>=2:a/=2
        pos.append(a)
        b=neg[-1]/3
        while b<1:b*=2
        neg.append(b)
    vals=[1/v for v in neg[:0:-1]+pos]
    D=math.lcm(*(v.denominator for v in vals));pref=[0]
    for v in vals:pref.append(pref[-1]+v.numerator*(D//v.denominator))
    sums=[pref[i+L]-pref[i] for i in range(L)]
    best=max(sums);q=Q(best,L*D)
    return sums[L-1-witness]==best and upper==((q.numerator*SCALE+q.denominator-1)//q.denominator)

def peak_record(L):
    h,k=peak(L);u=(h.numerator*SCALE+h.denominator-1)//h.denominator
    need(check_peak(L,u,k),'rotation peak replay mismatch')
    return dict(window=L,upper_scaled=u,scale=SCALE,maximizing_phase_index=k)

def correction(M,L,upper):
    need(type(M) is int and M>=3 and L-1<3*M,'window correction not bounded')
    return Q(3*M,3*M-L+1)*Q(upper,SCALE)

def cycle_interval(M,L,upper):
    l2,u2=log_bounds(2);l3,u3=log_bounds(3)
    return l3/u2,(u3+correction(M,L,upper)/(3*M))/l2

def cert(M,L=1024):
    r=peak_record(L);lo,hi=cycle_interval(M,L,r['upper_scaled']);a,b,c,d,p,q=farey_search(lo,hi)
    return dict(minimum=M,peak=r,left=[a,b],right=[c,d],mediant=[p,q],minimum_odd_steps=q,minimum_total_shortcut_steps=p,
                previous_sigma=cycle_certificate(M)['minimum_odd_steps'])

def check_cert(c):
    r=c['peak'];L=r['window'];u=r['upper_scaled']
    if r['scale']!=SCALE or not check_peak(L,u,r['maximizing_phase_index']):return False
    lo,hi=cycle_interval(c['minimum'],L,u);a,b=c['left'];x,y=c['right'];p,q=c['mediant']
    return b>0 and y>0 and b*x-a*y==1 and Q(a,b)<=lo<hi<=Q(x,y) and (p,q)==(a+x,b+y) and lo<Q(p,q)<hi and p==c['minimum_total_shortcut_steps'] and q==c['minimum_odd_steps'] and c['previous_sigma']==cycle_certificate(c['minimum'])['minimum_odd_steps']

def exact_window(xs,upper):
    L=len(xs);M=min(xs)
    if M<3 or L-1>=3*M:return False
    # Exact harmonic bound, no logarithms or floating-point decisions.
    return sum(Q(M,x) for x in xs)<=L*correction(M,L,upper)

def coprime_product(xs):
    """Distinct odd inputs >=5, not divisible by 3. Exact power-18 bound."""
    need(len(set(xs))==len(xs) and all(x>=5 and x%2 and x%3 for x in xs),'invalid distinct odd list')
    prod=Q(1);s1=s5=0
    for x in xs:
        prod*=Q(3*x+1,3*x)
        if x%6==1:s1+=1
        else:s5+=1
    return prod**18 <= Q(3*s5+1)*Q(3*s1+2,2)

def run(seed=20261202):
    rng=random.Random(seed);counts=collections.Counter();peaks=[peak_record(L) for L in (8,16,32,64,128,256,512,1024,2048)]
    upper={r['window']:r['upper_scaled'] for r in peaks}
    # The spectral constraint is tested on actual odd orbit segments, not random parity models.
    for i in range(512):
        L=(8,16,32,64)[i%4];x=rng.getrandbits(192)|1|(1<<191);xs=[]
        for j in range(L):
            xs.append(x);y,a=odd_next(x);need((y<<a)==3*x+1 and y&1,'odd map error');counts['odd_map_identities']+=1;x=y
        need(exact_window(xs,upper[L]),'spectral harmonic bound failed');counts['exact_harmonic_windows']+=1
        ys=[v for v in dict.fromkeys(xs) if v>=5 and v%3]
        need(coprime_product(ys),'coprime product bound failed');counts['coprime_product_checks']+=1
    # Challenge with arbitrary distinct odd inputs, including the extremal smallest residues.
    for i in range(256):
        xs=rng.sample([x for x in range(5,1200,2) if x%3],1+i%80)
        need(coprime_product(xs),'arbitrary product failed');counts['coprime_product_checks']+=1
    for k in (8,16,32,64,128,256,512,1024,2048,4096):
        n=(1<<k)-1;x=n;xs=[]
        L=min(64,k)
        for j in range(k):
            need(x==3**j*(1<<(k-j))-1 and x&1,'all-odd expanding prefix mismatch')
            if j<L:xs.append(x)
            x=(3*x+1)//2;need(x>n,'expected expansion');counts['expanding_prefix_steps']+=1
        need(exact_window(xs,upper[L]),'expanding-prefix harmonic bound failed');counts['expanding_prefix_windows']+=1
    # Exact local first-descent verification for the smaller cycle-minimum premise.
    for n in range(2,1000001):
        x=n
        for _ in range(10000):
            x=(3*x+1)//2 if x&1 else x//2
            if x<n:break
        else:raise ValueError('local descent unresolved')
        counts['local_first_descents']+=1
    certs=[cert(1000001),cert(1<<71)]
    for c in certs:
        need(check_cert(c),'cycle certificate failed');counts['cycle_certificates']+=1
        for field in ('minimum_odd_steps','minimum_total_shortcut_steps','left','peak'):
            bad=json.loads(json.dumps(c))
            if field=='peak':bad[field]['upper_scaled']+=1
            elif field=='left':bad[field][0]+=1
            else:bad[field]+=1
            need(not check_cert(bad),'malformed certificate passed');counts['malformed_cycle_rejections']+=1
    return dict(version=VERSION,seed=seed,counts=dict(counts),rotation_peaks=peaks,cycle_certificates=certs,
        local_minimum_basis='fresh first-descent verification through 1000000',external_minimum_basis='Barina 2025 verification below 2^71; not rerun locally',
        proof_status='OPEN: equidistribution is necessary, not a contradiction; longer cycles not excluded')

def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='mode',required=True)
    a=sp.add_parser('audit');a.add_argument('--out',type=Path,required=True);a.add_argument('--seed',type=int,default=20261202)
    v=sp.add_parser('verify');v.add_argument('file',type=Path);v.add_argument('--pin',required=True)
    a=p.parse_args();start=time.perf_counter()
    if a.mode=='audit':
        need(not a.out.exists(),'refusing to overwrite evidence');r=run(a.seed);rows,pin=chain([r]);a.out.write_text(json.dumps(dict(rows=rows,pin=pin),indent=2)+'\n');print(json.dumps(r,indent=2));print('PIN',pin)
    else:
        data=json.loads(a.file.read_text());rows,pin=unchain(data['rows']);need(pin==a.pin==data['pin'] and len(rows)==1,'pin mismatch');need(run(rows[0]['seed'])==rows[0],'deterministic replay mismatch');print('PASS',pin)
    print('elapsed_seconds',time.perf_counter()-start)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Spectral_Carry_Closure.py
FILES['CornfieldLabs_Collatz_Spectral_Carry_Closure.py'] = r'''#!/usr/bin/env python3
"""CornfieldLabs Collatz Omega Lambda | Spectral Carry Closure.
Additive research extension; standard library; Ramanujan hash-chain replay.
Exact finite valuation cylinders, mixed-radix digits, shell counts, cycle tests.
Universal Collatz remains OPEN. No autonomous Agent GI invocation.
"""
import argparse, collections, itertools, json, math, random, time
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain, strict
VERSION='collatz-omega-lambda-1'

def need(ok,msg):
    if not ok: raise ValueError(msg)

def odd_next(x):
    need(type(x) is int and x>0 and x&1,'positive odd required')
    z=3*x+1; a=(z&-z).bit_length()-1
    return z>>a,a

def cylinder(word):
    """r + 2^(S+1)t -> y + 2*3^k t, t>=0; digit d at each extension."""
    r,y,S,P,B=1,1,0,1,0; digits=[]
    for a in word:
        need(type(a) is int and a>=1,'invalid valuation')
        q=1<<a; d=((q//2-(3*y+1)//2)*pow(3*P,-1,q))%q
        r+= (2<<S)*d
        z=3*y+1+6*P*d; need(z%q==0 and (z//q)&1,'invalid endpoint')
        y=z//q; B=3*B+(1<<S);S+=a;P*=3;digits.append(d)
        need((1<<S)*y==P*r+B and 0<r<(2<<S) and r&1,'lattice identity')
    return dict(r=r,y=y,S=S,P=P,B=B,digits=digits)

def independent(word):
    """Independent direct affine congruence (no mixed-radix update)."""
    S=0;B=0;P=1
    for a in word:B=3*B+(1<<S);S+=a;P*=3
    D=1<<S;mod=2*D;r=((D-B)*pow(P,-1,mod))%mod
    return r,(P*r+B)//D,S,P,B

def count_interval(r,mod,lo,hi):
    need(lo<=hi and mod>0,'invalid interval')
    return (hi-1-r)//mod-(lo-1-r)//mod

def trajectory(n,k):
    xs=[n];word=[]
    for _ in range(k):n,a=odd_next(n);word.append(a);xs.append(n)
    return word,xs

def compositions(s,k):
    if k==1:
        if s>=1:yield (s,)
        return
    for a in range(1,s-k+2):
        for rest in compositions(s-a,k-1):yield (a,)+rest

def cycle(word,c):
    """Exact positive odd fixed point, if any; no float decisions."""
    delta=(1<<c['S'])-c['P']
    if delta<=0 or c['B']%delta:return None
    n=c['B']//delta
    if n<=0 or not n&1:return None
    if (n-c['r'])%(2<<c['S']):return None
    w,xs=trajectory(n,len(word));need(tuple(w)==tuple(word) and xs[-1]==n,'cycle checker disagreement')
    return n

def lattice_cycle(c):
    """Solve equality of the two arithmetic progressions, independently."""
    den=(2<<c['S'])-2*c['P'];num=c['y']-c['r']
    if den<=0 or num<0 or num%den:return None
    return c['r']+(2<<c['S'])*(num//den)

def floorlog_ratio(a,b):
    k=a.bit_length()-b.bit_length()
    if (a<(b<<k) if k>=0 else (a<<(-k))<b):k-=1
    return k

def phase_witness(word,u_num,u_den):
    """Realize the pure irrational-rotation carry word and valuation word jointly.
    u in (1,2) is a dyadic rational strictly away from all finite boundaries.
    Uses exact margin inequalities, not approximate logs.
    """
    c=cylinder(word);mod=2<<c['S'];S=0;B=0;P=1;bounds=[]
    for j in range(len(word)+1):
        b=floorlog_ratio(P*u_num,u_den);margin=(u_den<<(b+1))-P*u_num
        need(P*u_num>(u_den<<b) and margin>0,'phase lies on boundary')
        bounds.append((b,margin,u_den*(P*mod+B)))
        if j<len(word):B=3*B+(1<<S);S+=word[j];P*=3
    L=max(c['S']+1,u_den.bit_length())
    while any(m*(1<<L)<=e for _,m,e in bounds):L+=1
    target=(u_num<<L)//u_den;n=target+(c['r']-target)%mod
    w,xs=trajectory(n,len(word));need(w==list(word),'phase witness valuation failure')
    S=0
    for j,x in enumerate(xs):
        need(x.bit_length()-1==L+bounds[j][0]-S,'rotation carry word mismatch')
        if j<len(word):S+=word[j]
    return n,L

def run(seed=20261203):
    rng=random.Random(seed);counts=collections.Counter();carry_examples=[]
    for i in range(2048):
        k=1+i%48;w=[rng.randint(1,8) for _ in range(k)];c=cylinder(w);r,y,S,P,B=independent(w)
        need((c['r'],c['y'],c['S'],c['P'],c['B'])==(r,y,S,P,B),'independent cylinder mismatch');counts['independent_cylinders']+=1
        for t in (0,1,rng.getrandbits(128)):
            n=r+(2<<S)*t;ww,xs=trajectory(n,k);need(ww==w and xs[-1]==y+2*P*t,'direct trajectory mismatch');counts['endpoint_replays']+=1
        # Exact leading h bits plus prescribed valuation word in a complete shell.
        h=1+i%12;b=rng.randrange(1<<h);L=S+1+h+rng.randrange(1,8)
        lo=( (1<<h)+b )<<(L-h);hi=lo+(1<<(L-h));mod=2<<S
        total=count_interval(r,mod,lo,hi);need(total==1<<(L-h-S-1),'shell factorization failure');counts['exact_shell_counts']+=1
        n=lo+(r-lo)%mod;need(lo<=n<hi,'missing leading prefix');ww,xs=trajectory(n,k);need(ww==w,'joint leading/trailing failure');counts['joint_realizations']+=1
        # The leading-scale recurrence must agree bit for bit.
        for x,z,a in zip(xs,xs[1:],w):
            carry=(3*x+1).bit_length()-x.bit_length()
            need(carry in (1,2) and z.bit_length()-x.bit_length()==carry-a,'carry identity failure');counts['carry_steps']+=1
        # Mixed-radix digits recover the actual low binary word of (n-1)/2.
        packed=shift=0
        for a,d in zip(w,c['digits']):packed|=d<<shift;shift+=a
        need(packed==(r-1)//2 and packed==(n//2)% (1<<S),'digit reconstruction failed');counts['digit_reconstructions']+=1
    # Joint exact rotation-carry word and arbitrary valuation word.
    for i in range(512):
        w=[rng.randint(1,8) for _ in range(1+i%48)];h=1+i%12
        u_num=(1<<(h+1))+2*rng.randrange(1<<h)+1;u_den=1<<(h+1)
        phase_witness(w,u_num,u_den);counts['exact_rotation_word_witnesses']+=1
        counts['exact_rotation_word_steps']+=len(w)
    # Finite positive starts must have zero extension digits after their
    # binary support has been exhausted. Verify on actual long trajectories.
    for i in range(1024):
        n=rng.getrandbits(1+i%256)|1;x=n;w=[];S=0
        while S<n.bit_length()+1:
            x,a=odd_next(x);w.append(a);S+=a
        split=len(w)
        for _ in range(12):x,a=odd_next(x);w.append(a)
        c=cylinder(w);need(c['r']==n and not any(c['digits'][split:]),'zero-tail criterion failure')
        counts['zero_tail_controls']+=1
    # Explicit expanding, nonperiodic infinite word construction: at powers
    # of two force a nonzero extension digit, elsewhere use valuation one.
    # Each finite prefix is realizable, but no positive start realizes all.
    w=[];events=[];S=0;r=y=P=1
    for j in range(1,2049):
        forced=j&(j-1)==0
        a=(3 if odd_next(y)[1]==2 else 2) if forced else 1
        q=1<<a;d=((q//2-(3*y+1)//2)*pow(3*P,-1,q))%q
        if forced:need(d!=0,'forced digit is zero');events.append(j)
        r+=(2<<S)*d;y=(3*y+1+6*P*d)//q;S+=a;P*=3;w.append(a)
        if j>=32:need(P>(1<<S),'expected eventual coefficient expansion')
    c=cylinder(w);need(c['r']==r and c['y']==y,'constructed word replay failed')
    counts['constructed_nonperiodic_prefix_steps']=len(w);counts['forced_nonzero_digits']=len(events)
    # A separate population audit: all odds in one dyadic shell, grouped by
    # leading mantissa and valuation word, with exact finite-interval counts.
    L,h,k=16,3,4;hist=collections.Counter()
    for n in range((1<<L)+1,1<<(L+1),2):
        b=(n-(1<<L))>>(L-h);w,_=trajectory(n,k);hist[(b,tuple(w))]+=1;counts['population_inputs']+=1
    for (b,w),cnt in hist.items():
        c=cylinder(w);lo=((1<<h)+b)<<(L-h);hi=lo+(1<<(L-h));need(count_interval(c['r'],2<<c['S'],lo,hi)==cnt,'population count mismatch');counts['population_cell_checks']+=1
    # Every leading bin, with arbitrarily long all-valuation-1 prefixes.
    for k in (8,32,128,512,2048,4096):
        c=cylinder([1]*k);need(c['r']==(2<<k)-1,'expanding cylinder mismatch')
        h=4;L=k+1+h+2
        for b in range(1<<h):
            lo=((1<<h)+b)<<(L-h);n=lo+(c['r']-lo)%(2<<k);w,xs=trajectory(n,k)
            need(w==[1]*k and all(y>x for x,y in zip(xs,xs[1:])),'expansion failed');counts['adversarial_phase_bins']+=1
            counts['adversarial_expanding_steps']+=k
        carry_examples.append(dict(odd_steps=k,leading_bins=1<<h,start_bits=L+1,valuation_sum=k))
    # Enumerate every possible positive cycle word with <=12 odd steps.
    # Any nontrivial positive cycle has min>=3, hence 3^k < 2^S <= (10/3)^k.
    # Use exact integer tests for this finite range. The known 1-cycle is a control.
    control=cylinder([2]);need(cycle([2],control)==lattice_cycle(control)==1,'trivial cycle failed')
    periods=[]
    for k in range(1,13):
        words=0;hits=0;eligible=[]
        for S in range(k,2*k+1):
            if (1<<S)<=3**k or (1<<S)*3**k>10**k:continue
            eligible.append(S)
            for w in compositions(S,k):
                c=cylinder(w);n=cycle(w,c);need(n==lattice_cycle(c),'independent fixed point mismatch');words+=1
                if n is not None:need(n==1,'NONTRIVIAL CYCLE FOUND');hits+=1
        periods.append(dict(odd_period=k,eligible_valuation_sums=eligible,words_checked=words,positive_fixed_points=hits))
        counts['cycle_words_checked']+=words
    # Repeat known trivial word as a positive checker control.
    for k in range(1,33):
        c=cylinder([2]*k);need(cycle([2]*k,c)==lattice_cycle(c)==1,'repeated trivial control failed');counts['trivial_cycle_controls']+=1
    return dict(version=VERSION,seed=seed,counts=dict(counts),expanding_prefixes=carry_examples,cycle_periods=periods,
        proof_status='OPEN: finite leading/trailing independence; arbitrary divergent trajectories and longer cycles not excluded')

def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='mode',required=True)
    a=sp.add_parser('audit');a.add_argument('--seed',type=int,default=20261203);a.add_argument('--out',type=Path,required=True)
    v=sp.add_parser('verify');v.add_argument('file',type=Path);v.add_argument('--pin',required=True)
    a=p.parse_args();t=time.perf_counter()
    if a.mode=='audit':
        need(not a.out.exists(),'refusing overwrite');r=run(a.seed);rows,pin=chain([r]);a.out.write_text(json.dumps(dict(rows=rows,pin=pin),indent=2)+'\n');print(json.dumps(r,indent=2));print('PIN',pin)
        bad=json.loads(json.dumps(rows));bad[0]['payload']['counts']['independent_cylinders']+=1
        try:unchain(bad)
        except (ValueError,KeyError):print('Altered ledger rejected')
        else:raise ValueError('tamper not rejected')
    else:
        data=strict(a.file.read_bytes());rows,pin=unchain(data['rows']);need(pin==a.pin==data['pin'] and len(rows)==1,'pin mismatch');need(run(rows[0]['seed'])==rows[0],'replay mismatch');print('PASS',pin)
    print('elapsed_seconds',time.perf_counter()-t)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Binary_Extinction.py
FILES['CornfieldLabs_Collatz_Binary_Extinction.py'] = r'''#!/usr/bin/env python3
"""CornfieldLabs Collatz Omega Theta | Binary Extinction and Cyclic Rigidity.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC (research extension).
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Exact repeated-window certificates and balanced-cycle exclusion.
Universal Collatz remains OPEN. No external solver or autonomous GI invocation.
"""
import argparse, collections, itertools, json, math, random, time
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain, strict
from CornfieldLabs_Collatz_Spectral_Carry_Closure import cylinder, trajectory, independent
VERSION='collatz-omega-theta-1'

def need(ok,msg):
    if not ok: raise ValueError(msg)

def affine(w):
    """Independent sum formula: 2^S U^k(x)=3^k x+B."""
    S=0; terms=[];k=len(w)
    for i,a in enumerate(w):
        need(type(a) is int and a>=1,'bad valuation')
        terms.append((3**(k-1-i))<<S);S+=a
    return S,sum(terms)

def joint_modulus(past,future):
    return (3**len(past)) << (sum(future)+1)

def first_repeat(w,L):
    seen={}
    for j in range(len(w)-L+1):
        block=tuple(w[j:j+L])
        if block in seen:return seen[block],j,block
        seen[block]=j
    return None

def ceildiv(a,b):return -(-a//b)

def seed_lower_bound(j,past,future):
    """If two distinct odd values at indices i<j share these windows,
    n+1 > modulus*(2/3)^j, because x_j+1 and x_i+1 are at most
    (n+1)*(3/2)^j. Return exact integer lower bound on n.
    """
    Q=joint_modulus(past,future)
    return (Q<<j)//(3**j)

def fibword(N):
    w=(1,)
    while len(w)<N:w=tuple(a for x in w for a in ((1,2) if x==1 else (1,)))
    return w

def mechanical(k,S,t=0):
    need(k>=1 and S>=k and 0<=t<k,'bad mechanical parameters')
    return tuple(((i+1)*S+t)//k-(i*S+t)//k for i in range(k))

def balanced(w):
    k=len(w);ww=w+w;P=[0]
    for a in ww:P.append(P[-1]+a)
    for L in range(1,k):
        v=[P[i+L]-P[i] for i in range(k)]
        if max(v)-min(v)>1:return False
    return True

def swap_witness(w,z):
    """Two equal-total words that differ at adjacent swapped positions."""
    need(len(w)==len(z) and sum(w)==sum(z),'not equal totals')
    diff=[i for i,(a,b) in enumerate(zip(w,z)) if a!=b]
    if len(diff)!=2 or diff[1]!=diff[0]+1:return None
    i=diff[0]
    if (w[i],w[i+1])!=(z[i+1],z[i]):return None
    return i,abs(w[i]-z[i])

def mechanical_certificate(k,S):
    """For primitive mechanical words, intercept 1/k is a rotation of
    intercept 0; their only changed internal prefix sum differs by 1."""
    need(k>=2 and math.gcd(k,S)==1 and S>=k,'primitive word required')
    w,z=mechanical(k,S),mechanical(k,S,1)
    rotation=pow(S,-1,k);need(z==w[rotation:]+w[:rotation],'rotation mismatch')
    cert=swap_witness(w,z);need(cert is not None and cert[1]==1,'swap mismatch')
    i,g=cert;_,B=affine(w);_,C=affine(z);D=(1<<S)-3**k
    factor=(3**(k-2-i))<<(sum(w[:i])+min(w[i],w[i+1]))
    need(abs(B-C)==factor,'numerator difference mismatch')
    if D>0:need(math.gcd(D,factor)==1 and D!=1,'impossible denominator case')
    return dict(k=k,S=S,rotation=rotation,swap=i,positive_denominator=D>0,denominator=D)

def audit(seed):
    rng=random.Random(seed);cnt=collections.Counter();ex=[]
    # Random positive finite cylinders: identical past/future implies the
    # exact CRT modulus even when the two starts are not on one orbit.
    for _ in range(2048):
        L=rng.randrange(0,17);R=rng.randrange(1,19);w=tuple(rng.randrange(1,7) for _ in range(L+R))
        c=cylinder(w);n=c['r'];m=n+(2<<c['S'])*rng.randrange(1,1000)
        a,x=trajectory(n,L+R);b,y=trajectory(m,L+R)
        need(tuple(a)==tuple(b)==w,'cylinder witness failed')
        Q=joint_modulus(w[:L],w[L:]);need((y[L]-x[L])%Q==0 and abs(y[L]-x[L])>=Q,'CRT witness failed')
        cnt['joint_window_checks']+=1
        need(c['r']==independent(w)[0],'independent cylinder mismatch');cnt['independent_cylinders']+=1
    # Actual orbit windows, including known cycles, overlapping windows,
    # and nonadjacent repeated blocks. Use exact integers throughout.
    for _ in range(256):
        n=rng.getrandbits(48)|1;w,x=trajectory(n,160)
        for L,R in ((0,1),(0,3),(0,6),(1,2),(3,3),(5,5),(8,8)):
            last={}
            for j in range(L,len(w)-R+1):
                b=tuple(w[j-L:j+R]);i=last.get(b)
                if i is not None:
                    Q=joint_modulus(b[:L],b[L:]);need((x[j]-x[i])%Q==0,'orbit CRT mismatch')
                    if x[i]!=x[j]:
                        need(n>=seed_lower_bound(j,b[:L],b[L:]),'height bound failed');cnt['distinct_orbit_repeats']+=1
                    else:cnt['equal_orbit_repeats']+=1
                last[b]=j
    # Fibonacci valuations form a low-complexity aperiodic word. Record
    # exact lower bounds for any positive start that realizes each prefix.
    # If that start is eventually periodic it cannot realize the full word.
    f=fibword(8192)
    for L in (8,16,32,64,128,256,512,1024,2048):
        i,j,b=first_repeat(f,L);need(j<=L+1,'unexpected Fibonacci repeat')
        lower=seed_lower_bound(j,(),b)
        # For a finite word the equal-state alternative is also eliminated
        # if later valuations at the two positions disagree in that prefix.
        d=next((d for d in range(L,len(f)-j) if f[i+d]!=f[j+d]),None)
        need(d is not None,'missing finite distinguishing continuation')
        prefix_len=j+d+1;c=cylinder(f[:prefix_len]);need(c['r']>=lower,'finite lower bound contradicted')
        ex.append(dict(window=L,first=i,second=j,valuation_sum=sum(b),distinguishing_offset=d,required_prefix=prefix_len,seed_lower_bound_bits=lower.bit_length(),seed_lower_bound=hex(lower),least_representative_bits=c['r'].bit_length()))
        cnt['fibonacci_extinction_controls']+=1
    # Exact balanced-cycle witnesses across primitive periods and totals.
    samples=[]
    for k in range(2,129):
        for S in range(k+1,2*k):
            if math.gcd(k,S)!=1:continue
            c=mechanical_certificate(k,S);cnt['mechanical_cycle_certificates']+=1
            cnt['positive_denominator_exclusions']+=c['positive_denominator']
            if (k,S) in ((13,21),(41,65),(53,84),(106,169)):samples.append(c)
    # Exhaustive two-symbol cyclic words: every balanced word is a rotation
    # of a mechanical word; after reducing its period apply the theorem.
    for k in range(1,13):
        for w in itertools.product((1,2),repeat=k):
            cnt['binary_cycle_words']+=1
            if not balanced(w):continue
            cnt['balanced_cycle_words']+=1
            S=sum(w);g=math.gcd(k,S);q=k//g
            a=mechanical(k,S);need(any(w==a[j:]+a[:j] for j in range(k)),'balanced characterization failed')
            if q==1:
                need(len(set(w))==1,'period reduction failed')
                if w[0]==2:cnt['trivial_cycle_word_controls']+=1
                else:cnt['constant_expanding_word_exclusions']+=1
            else:
                need(w==w[:q]*g,'primitive period reduction failed');mechanical_certificate(q,S//g);cnt['balanced_primitive_reductions']+=1
            c=cylinder(w);D=(1<<c['S'])-c['P'];n=c['B']//D if D>0 and c['B']%D==0 else None
            need(n is None or n==1,'nontrivial balanced fixed point')
    # Explicit unbalanced family of cyclic words with a single adjacent
    # swap between two rotations (gaps one or two), including cases with
    # valuation alphabet {1,2,3}. Check the general numerator identity.
    for k in range(2,9):
        for w in itertools.product((1,2,3),repeat=k):
            S,B=affine(w);D=(1<<S)-3**k
            if D<=0:continue
            for t in range(1,k):
                z=w[t:]+w[:t];c=swap_witness(w,z)
                if c is None:continue
                i,g=c;_,C=affine(z);F=(3**(k-2-i))<<(sum(w[:i])+min(w[i],w[i+1]));need(abs(B-C)==F*((1<<g)-1),'general swap formula failed')
                need(D!=1 and not ((1<<g)-1)%D==0,'unexpected possible positive cycle');cnt['general_swap_exclusions']+=1;break
    return dict(version=VERSION,seed=seed,counts=dict(cnt),fibonacci_certificates=ex,cycle_examples=samples,scope='Finite arithmetic audit of unrestricted scoped theorems. Universal divergence and unbalanced cycles remain OPEN.')

def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='mode',required=True);a=s.add_parser('audit');a.add_argument('--seed',type=int,default=20261203);a.add_argument('--out',type=Path,required=True);v=s.add_parser('verify');v.add_argument('file',type=Path);v.add_argument('--pin',required=True);a=p.parse_args();t=time.perf_counter()
    if a.mode=='audit':
        need(not a.out.exists(),'refusing overwrite');r=audit(a.seed);rows,pin=chain([r]);a.out.write_text(json.dumps(dict(rows=rows,pin=pin),indent=2)+'\n');print(json.dumps(r,indent=2));print('PIN',pin)
        bad=json.loads(json.dumps(rows));bad[0]['payload']['counts']['joint_window_checks']+=1
        try:unchain(bad)
        except (ValueError,KeyError):print('Altered ledger rejected')
        else:raise ValueError('tamper accepted')
    else:
        d=strict(a.file.read_bytes());rows,pin=unchain(d['rows']);need(pin==a.pin==d['pin'] and len(rows)==1,'pin mismatch');need(audit(rows[0]['seed'])==rows[0],'replay mismatch');print('PASS',pin)
    print('elapsed_seconds',time.perf_counter()-t)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Complexity_Contraction.py
FILES['CornfieldLabs_Collatz_Complexity_Contraction.py'] = r'''#!/usr/bin/env python3
"""CornfieldLabs Collatz Omega Psi | Complexity-Induced Contraction.
Additive research extension; standard-library Python. Uses Lambda cylinder
coordinates and Ramanujan evidence chaining. Universal Collatz remains OPEN.
"""
import argparse, collections, itertools, json, math, random, time
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain, strict
from CornfieldLabs_Collatz_Spectral_Carry_Closure import odd_next, cylinder, independent, trajectory
VERSION='collatz-omega-psi-1'

def need(ok,msg):
    if not ok: raise ValueError(msg)

def affine(w):
    s=b=0
    for a in w:
        need(type(a) is int and a>0,'bad valuation');b=3*b+(1<<s);s+=a
    return s,b

def direct_b(w):
    return sum(3**(len(w)-1-i)*(1<<sum(w[:i])) for i in range(len(w)))

def clipped(a): return min(a,4)

def contraction(n,word):
    """Sufficient test: if n>=33 and 5*sum min(a,4)>=8*k, there is descent
    at or before k. Verify the supplied word on the original seed first.
    """
    need(n>=33 and n%2 and len(word)>0,'bad certificate domain')
    x=n;below=False;c=0
    for a in word:
        x,b=odd_next(x);need(a==b,'false valuation');c+=clipped(b);below |= x<n
    qualifies=5*c>=8*len(word)
    need(not qualifies or below,'contraction implication failed')
    return qualifies,below

def defect_check(counts):
    """Exact TV distance from truncated geometric (4,2,1,1)/8.
    Non-descent certificates have clipped mean < 8/5.
    """
    k=sum(counts);need(k>0,'empty counts')
    c=sum((a+1)*n for a,n in enumerate(counts))
    tv_num=sum(abs(8*n-q*k) for n,q in zip(counts,(4,2,1,1)))
    if 5*c<8*k:need(120*tv_num>11*16*k,'TV bound failure')
    return c,tv_num,16*k

def extend(state,a):
    r,y,s,p=state;q=1<<a
    d=((q//2-(3*y+1)//2)*pow(3*p,-1,q))%q
    r+=(2<<s)*d;y=(3*y+1+6*p*d)//q;s+=a;p*=3
    need(y&1 and 0<r<(2<<s),'bad digit extension')
    return (r,y,s,p),d

def complexity_word(stages=8):
    """Each bit is 12 or 21. Each stage embeds every binary word of its
    length, then forces a nonzero extension digit. All finite prefixes
    are compatible, all coefficients expand, but no finite positive seed
    realizes the entire infinite construction.
    """
    state=(1,1,0,1);word=[];digits=[];bits=[];events=[];records=[]
    def append(bit):
        nonlocal state
        bits.append(bit)
        for a in ((1,2) if bit==0 else (2,1)):
            state,d=extend(state,a);word.append(a);digits.append(d)
            need(state[3]>=(1<<state[2]),'nonexpanding prefix')
    for _ in range(3):append(0)
    for k in range(1,stages+1):
        begin=len(bits)
        for w in itertools.product((0,1),repeat=k):
            for bit in w:append(bit)
        # d=0 iff the next valuation equals the actual endpoint valuation.
        a=odd_next(state[1])[1];force=len(word)
        append(1 if a==1 else 0);need(digits[force]>0,'forced digit absent');events.append(force)
        r,y,s,p=state
        need(s==3*len(bits),'balanced block mean failure')
        seen={tuple(bits[i:i+k]) for i in range(len(bits)-k+1)}
        need(len(seen)==1<<k,'missing embedded pattern')
        records.append(dict(stage=k,blocks=len(bits),valuations=len(word),distinct_aligned_factors=len(seen),forced_digit_index=force,least_seed_bits=r.bit_length(),coefficient_numerator_bits=p.bit_length(),coefficient_denominator_bits=s+1,stage_start=begin))
    c=cylinder(word);r,y,s,p=state
    need((c['r'],c['y'],c['S'],c['P'],c['digits'])==(r,y,s,p,digits),'Lambda disagreement')
    need(independent(word)==(r,y,s,p,c['B']),'independent affine disagreement')
    w,x=trajectory(r,len(word));need(w==word and x[-1]==y and min(x)==r,'finite non-descent failed')
    need(all(a!=b or b!=d for a,b,d in zip(word,word[1:],word[2:])),'run bound failed')
    return dict(stages=records,valuations=len(word),forced_nonzero_digits=len(events),least_seed_bits=r.bit_length(),mean_valuation='3/2',max_run_length=2)

def strip23(x):
    x=abs(x)
    if not x:return 0
    while x%2==0:x//=2
    while x%3==0:x//=3
    return x

def cores(w,t):
    """Rotate two cyclic shifts together to maximize a shared suffix.
    The minimal cyclic mismatch span is h. Both h-symbol cores have
    equal length and valuation sum. Remaining suffix is identical.
    """
    k=len(w);z=w[t:]+w[:t];m=[i for i in range(k) if w[i]!=z[i]]
    if not m:return None
    gap,i=max((((m[(j+1)%len(m)]-v)%k),m[(j+1)%len(m)]) for j,v in enumerate(m))
    h=k-gap+1;u=w[i:]+w[:i];v=z[i:]+z[:i]
    need(u[h:]==v[h:] and sum(u[:h])==sum(v[:h]),'core alignment failed')
    return i,h,u,v

def local_cert(w,t,limit=5):
    c=cores(w,t)
    if c is None:return None
    i,h,u,v=c
    if h>limit:return None
    b=affine(u[:h])[1];e=affine(v[:h])[1];d=abs(b-e)
    if not d:return None
    return dict(shift=t,start=i,span=h,core_u=list(u[:h]),core_v=list(v[:h]),difference=d,normalized=strip23(d))

def check_local(w,cert):
    """Separate direct-sum checker: reject a forged core or normalized
    difference. Does not need to trust the alignment/search routine.
    """
    k=len(w);t=cert['shift'];i=cert['start'];h=cert['span']
    need(0<t<k and 0<=i<k and 2<=h<=k,'invalid local indices')
    u=w[i:]+w[:i];j=(i+t)%k;v=w[j:]+w[:j]
    need(list(u[:h])==cert['core_u'] and list(v[:h])==cert['core_v'] and u[h:]==v[h:],'local word mismatch')
    need(sum(u[:h])==sum(v[:h]),'local sum mismatch')
    d=abs(direct_b(u[:h])-direct_b(v[:h]));need(d>0 and d==cert['difference'] and strip23(d)==cert['normalized'],'local difference mismatch')
    need(abs(direct_b(u)-direct_b(v))==3**(k-h)*d,'local factor identity failed')
    return cert['normalized']

def cycle_filter(w,limit=5):
    s,b=affine(w);D=(1<<s)-3**len(w);g=0;cs=[];old=False
    if D<=0:return D,g,cs,old
    for t in range(1,len(w)):
        c=local_cert(w,t,limit)
        if c is None:continue
        g=math.gcd(g,check_local(w,c));cs.append(c)
        if c['span']==2 and abs(c['core_u'][0]-c['core_u'][1])<=2:old=True
    # Any positive cycle must have D divide g (when at least one nonzero local difference exists).
    if g and g%D:need(b%D!=0,'local gcd excluded integral fixed point')
    return D,g,cs,old

def audit(seed):
    rng=random.Random(seed);cnt=collections.Counter();examples=[]
    need(100**5<256*33**5,'rational contraction bound failed')
    # Eliminate the finite lower range, independent of external verification.
    for n in range(2,33):
        x=n
        while x>=n:x=x//2 if x%2==0 else (3*x+1)//2
        cnt['small_seed_descent']+=1
    # Uniform odd-residue distribution, exactly, not an orbit independence assumption.
    bins=[0]*4
    for n in range(1,1<<16,2):bins[clipped(odd_next(n)[1])-1]+=1
    need(bins==[16384,8192,4096,4096],'uniform residue law mismatch');cnt['uniform_seed_controls']=sum(bins)
    for n in range(33,40001,2):
        x=n;counts=[0]*4;w=[]
        for _ in range(512):
            x,a=odd_next(x);w.append(a);counts[clipped(a)-1]+=1
            c,tv_num,tv_den=defect_check(counts)
            if x>=n:
                need(5*c<8*len(w),'non-descent mean violated');cnt['non_descent_prefixes']+=1
            else:
                q,below=contraction(n,w);need(below,'descent missing');cnt['first_descent_controls']+=1;cnt['clipped_certificate_sufficient']+=q;break
        else:cnt['unresolved_seed_controls']+=1
    for _ in range(512):
        n=rng.getrandbits(128)|1|(1<<127);w,x=trajectory(n,32);contraction(n,w);cnt['random_segment_controls']+=1
    # Find maximal language complexity without forcing arithmetic contraction.
    formal=complexity_word();cnt['formal_word_prefix_steps']=formal['valuations'];cnt['forced_nonzero_digits']=formal['forced_nonzero_digits']
    # All words, not just balanced words, on 4 symbols through length 7.
    # Count oriented words rather than independent cycles.
    for k in range(1,8):
        for w in itertools.product(range(1,5),repeat=k):
            cnt['cycle_words']+=1;D,g,cs,old=cycle_filter(w)
            if D<=0:cnt['nonpositive_denominators']+=1;continue
            cnt['positive_denominators']+=1;cnt['local_difference_certificates']+=len(cs)
            if old:cnt['theta_swap_exclusions']+=1
            if g and g%D:
                cnt['local_gcd_exclusions']+=1
                if not old:
                    cnt['additional_exclusions']+=1
                    if len(examples)<5 and max(c['span'] for c in cs)>2:examples.append(dict(word=list(w),denominator=D,gcd=g,certificates=cs))
            _,b=affine(w)
            if b%D==0:
                n=b//D;ww,xs=trajectory(n,k);need(n==1 and tuple(ww)==w and xs[-1]==n,'nontrivial integral cycle found');cnt['trivial_cycle_words']+=1
    need(examples,'no additional local exclusions')
    for ex in examples:
        w=tuple(ex['word']);c=ex['certificates'][0]
        for field in ('difference','normalized','span','start'):
            bad=dict(c);bad[field]+=1
            try:check_local(w,bad)
            except ValueError:cnt['altered_local_certificates_rejected']+=1
            else:raise ValueError('altered local certificate accepted')
    return dict(version=VERSION,seed=seed,counts=dict(cnt),formal_complexity=formal,local_cycle_examples=examples,uniform_clipped_counts=bins,exact_tv_bound='11/120',scope='Exact conditional contraction and local rearrangement theorems; finite tests only. Universal Collatz OPEN.')

def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='mode',required=True);a=s.add_parser('audit');a.add_argument('--seed',type=int,default=20261203);a.add_argument('--out',type=Path,required=True);v=s.add_parser('verify');v.add_argument('file',type=Path);v.add_argument('--pin',required=True);a=p.parse_args();t=time.perf_counter()
    if a.mode=='audit':
        need(not a.out.exists(),'refusing overwrite');r=audit(a.seed);rows,pin=chain([r]);a.out.write_text(json.dumps(dict(rows=rows,pin=pin),indent=2)+'\n');print(json.dumps(r,indent=2));print('PIN',pin)
        bad=json.loads(json.dumps(rows));bad[0]['payload']['counts']['cycle_words']+=1
        try:unchain(bad)
        except ValueError:print('Altered ledger rejected')
        else:raise ValueError('tamper accepted')
    else:
        d=strict(a.file.read_bytes());rows,pin=unchain(d['rows']);need(pin==a.pin==d['pin'] and len(rows)==1,'pin mismatch');need(audit(rows[0]['seed'])==rows[0],'replay mismatch');print('PASS',pin)
    print('elapsed_seconds',time.perf_counter()-t)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Spectral_Discrepancy.py
FILES['CornfieldLabs_Collatz_Spectral_Discrepancy.py'] = r'''#!/usr/bin/env python3
"""CornfieldLabs Collatz Omega Chi | Spectral Discrepancy Extinction.
Exact sharp block total-variation bounds and global cyclic gcd certificates.
Research extension; universal Collatz remains OPEN. Standard library only.
"""
import argparse, collections, itertools, json, math, random, time
from fractions import Fraction as F
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain, strict
from CornfieldLabs_Collatz_Spectral_Carry_Closure import odd_next, trajectory
from CornfieldLabs_Collatz_Complexity_Contraction import affine, direct_b, cycle_filter
VERSION='collatz-omega-chi-1'

def need(ok,msg):
    if not ok: raise ValueError(msg)

def sharp_bound(R,beta):
    """Minimum TV(P,Q_R) over probability laws with E_P[S]<=beta*R.
    Q_R(w)=2^-sum(w), with R positive integer valuations. Move mass from
    largest sums to the unique all-ones word. All computations rational.
    """
    need(type(R) is int and R>=1 and 1<beta<2,'invalid bound domain')
    target=(beta-1)*R; s=R; c=1; cum=sur=0
    while True:
        cum=2*cum+c; sur=2*sur+(s-R)*c
        den=1<<s
        if F(sur,den)>=target:break
        c=c*s//(s-R+1);s+=1
    tail=F(den-cum,den);tail_sur=R-F(sur,den)
    deficit=(2-beta)*R;partial=(deficit-tail_sur)/(s-R)
    need(0<=partial<=F(c,den),'invalid threshold')
    tv=tail+partial
    # Dual witness f(w)=min(S,t)-R, bounded by t-R.
    # E_Q f = cumulative surplus + (t-R)*tail.
    dual=(F(sur,den)+(s-R)*tail-target)/(s-R)
    need(tv==dual and 0<tv<1,'primal/dual mismatch')
    return dict(R=R,beta=str(beta),threshold=s,tail_mass=str(tail),partial_mass=str(partial),tv=str(tv),decimal=float(tv))

def verify_bound(cert):
    """Independent binomial tail evaluation; no threshold search recurrence."""
    R=cert['R'];b=F(cert['beta']);t=cert['threshold'];need(R>=1 and 1<b<2 and t>R,'bad threshold')
    den=1<<t
    # P(S_R>t) = P(Binomial(t,1/2)<R).
    def tail(k):
        c=1;z=1
        for i in range(1,k):c=c*(t-i+1)//i;z+=c
        return F(z,den)
    q=tail(R);sur=R*tail(R+1);part=((2-b)*R-sur)/(t-R)
    need(0<=part<=F(math.comb(t-1,R-1),den),'threshold is not optimal')
    need(q==F(cert['tail_mass']) and part==F(cert['partial_mass']) and q+part==F(cert['tv']),'bound certificate mismatch')
    need(float(q+part)==cert['decimal'],'decimal mismatch');return q+part

def cycle_certificate(w):
    S,B=affine(w);k=len(w);D=(1<<S)-3**k
    if D<=0:return None
    bs=[B];x=B
    for a in w:
        z=3*x+D;need(z%(1<<a)==0,'rotation transport failed');x=z>>a;bs.append(x)
    need(bs.pop()==B,'rotation failed to close')
    g=math.gcd(*bs);h=math.gcd(*(abs(b-B) for b in bs));delta=math.gcd(*(abs(a-w[0]) for a in w))
    need(g==math.gcd(D,B),'global gcd identity failed')
    cert=dict(word=list(w),D=D,numerators=bs,g=g,h=h,delta=delta,reduced_denominator=D//g)
    if h:
        a=min(w);need(h%(g<<a)==0 and (h//(g<<a))&1,'difference valuation failed')
        q=h//(g<<a);need(((1<<delta)-1)%q==0,'difference odd-part obstruction failed')
        cert['odd_difference_factor']=q
    return cert

def verify_cycle(c):
    w=tuple(c['word']);need(w and all(type(a) is int and a>0 for a in w),'bad word')
    k=len(w);D=(1<<sum(w))-3**k;need(D>0 and D==c['D'],'bad denominator')
    bs=[direct_b(w[i:]+w[:i]) for i in range(k)];need(bs==c['numerators'],'false rotation numerator')
    g=math.gcd(*bs);h=math.gcd(*(abs(b-bs[0]) for b in bs));delta=math.gcd(*(abs(a-w[0]) for a in w))
    need(g==c['g']==math.gcd(D,bs[0]) and h==c['h'] and delta==c['delta'] and c['reduced_denominator']==D//g,'gcd certificate mismatch')
    if h:
        q,rem=divmod(h,g<<min(w));need(not rem and q&1 and ((1<<delta)-1)%q==0 and q==c['odd_difference_factor'],'bad difference factor')
    else:need('odd_difference_factor' not in c,'constant word factor')
    return D//g

def empirical_tv(w,R):
    need(len(w)%R==0,'incomplete block')
    N=len(w)//R;counts=collections.Counter(tuple(w[i:i+R]) for i in range(0,len(w),R))
    # For unseen words P=0. TV=1-sum min(P,Q).
    return 1-sum(min(F(c,N),F(1,1<<sum(b))) for b,c in counts.items())

def audit(seed):
    rng=random.Random(seed);counts=collections.Counter();bounds=[];examples=[]
    need(3**200<2**317 and 100**5<256*33**5,'rational logarithm bounds')
    for n in range(3,33,2):
        x=n
        for _ in range(1000):
            x,a=odd_next(x)
            if x==1:break
        need(x==1,'small seed did not reach one');counts['small_seed_convergence']+=1
    for R in (1,2,4,8,16,32,64,128,256,512,1024,2048,4096):
        for beta in (F(8,5),F(317,200)):
            c=sharp_bound(R,beta);need(verify_bound(c)==F(c['tv']),'bound replay failed');bounds.append(c);counts['sharp_bound_certificates']+=1
    # Compare the exact sharp value against finite geometric cylinders.
    for R in range(1,5):
        for k in range(R,R+14):
            # independent exact negative-binomial identity, via a binary-trial DP
            dp=[1]+[0]*k
            for _ in range(k):
                for j in range(k,0,-1):dp[j]+=dp[j-1]
            a=sum(F(math.comb(s-1,R-1),1<<s) for s in range(R,k+1))
            need(a==1-F(sum(dp[:R]),1<<k),'negative binomial mismatch');counts['distribution_controls']+=1
    # Fixed finite-depth obstruction: arbitrary length all-one prefixes of actual integers.
    for R in (1,2,4,8,16,32,64,128,256):
        K=4;N=R*K;n=(1<<(N+1))-1;w,x=trajectory(n,N)
        need(w==[1]*N and min(x)==n,'all-one witness failed')
        v=empirical_tv(w,R);need(v==1-F(1,1<<R) and v>=verify_bound(sharp_bound(R,F(8,5))),'finite discrepancy mismatch');counts['finite_obstruction_witnesses']+=1
    # Finite genuine trajectories: only non-descent prefixes are used.
    for i in range(4096):
        n=rng.getrandbits(128)|1|(1<<127);x=n;w=[]
        for j in range(64):
            x,a=odd_next(x);w.append(a)
            if x<n:break
            need(5*sum(w)<8*len(w),'non-descent mean violation')
            for R in (1,2,4,8,16):
                if len(w)%R==0:
                    v=empirical_tv(w,R);need(v>=F(sharp_bound(R,F(8,5))['tv']),'empirical defect violation');counts['non_descent_block_checks']+=1
        counts['random_seed_controls']+=1
    # Cyclic candidates: all oriented words on 1..4 through length 7.
    for k in range(1,8):
        for w in itertools.product(range(1,5),repeat=k):
            counts['cycle_words']+=1;c=cycle_certificate(w)
            if c is None:counts['nonpositive_denominators']+=1;continue
            counts['positive_denominators']+=1;d=verify_cycle(c);counts['global_cycle_certificates']+=1
            if c['delta']==1:
                counts['unit_valuation_gap_words']+=1
                need(c['h']==c['g']<<min(w),'unit gap identity')
                need((d==1)==(c['h']==c['D']<<min(w)),'unit gap cycle criterion')
            _,g,cs,_=cycle_filter(w)
            local=bool(g and g%c['D']);counts['psi_local_exclusions']+=local
            if d>1:
                counts['global_exclusions']+=1
                if not local:
                    counts['additional_global_exclusions']+=1
                    if len(examples)<4 and c['delta']==1:examples.append(c)
            else:
                n=c['numerators'][0]//c['D'];ww,x=trajectory(n,k);need(tuple(ww)==w and x[-1]==n==1,'nontrivial positive cycle found');counts['trivial_words']+=1
    # Fresh larger word controls, including valuation gaps greater than one.
    for i in range(1024):
        k=rng.randrange(8,41);gap=1+i%4;base=1+i%3
        w=tuple(base+gap*rng.randrange(6) for _ in range(k));c=cycle_certificate(w)
        if c is None:counts['larger_nonpositive_denominators']+=1;continue
        d=verify_cycle(c);counts['larger_global_certificates']+=1
        need(d>1 or all(a==2 for a in w),'unexpected larger integral cycle')
    for c in examples:
        for field in ('D','g','h','delta','reduced_denominator'):
            bad=dict(c);bad[field]+=1
            try:verify_cycle(bad)
            except ValueError:counts['malformed_cycle_rejections']+=1
            else:raise ValueError('altered cycle accepted')
    for c in bounds:
        bad=dict(c);bad['tv']=str(F(c['tv'])+F(1,100))
        try:verify_bound(bad)
        except ValueError:counts['malformed_bound_rejections']+=1
        else:raise ValueError('altered bound accepted')
    return dict(version=VERSION,seed=seed,counts=dict(counts),block_bounds=bounds,cycle_examples=examples,scope='Exact sharp TV constraints and cyclic gcd identities; universal Collatz OPEN.')

def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='mode',required=True);a=sp.add_parser('audit');a.add_argument('--seed',type=int,default=20261203);a.add_argument('--out',type=Path,required=True);v=sp.add_parser('verify');v.add_argument('file',type=Path);v.add_argument('--pin',required=True);a=p.parse_args();t=time.perf_counter()
    if a.mode=='audit':
        need(not a.out.exists(),'refusing overwrite');r=audit(a.seed);rows,pin=chain([r]);a.out.write_text(json.dumps(dict(rows=rows,pin=pin),indent=2)+'\n');print(json.dumps(r['counts'],indent=2));print('R | beta | threshold | TV lower bound')
        for c in r['block_bounds']:print(c['R'],c['beta'],c['threshold'],f"{c['decimal']:.12f}")
        print('PIN',pin);bad=json.loads(json.dumps(rows));bad[0]['payload']['counts']['cycle_words']+=1
        try:unchain(bad)
        except ValueError:print('Altered ledger rejected')
        else:raise ValueError('altered ledger accepted')
    else:
        d=strict(a.file.read_bytes());rows,pin=unchain(d['rows']);need(pin==a.pin==d['pin'] and len(rows)==1,'pin mismatch');need(audit(rows[0]['seed'])==rows[0],'replay mismatch');print('PASS',pin)
    print('elapsed_seconds',time.perf_counter()-t)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Arithmetic_Transport.py
FILES['CornfieldLabs_Collatz_Arithmetic_Transport.py'] = r'''#!/usr/bin/env python3
"""CornfieldLabs Collatz Omega Z | Arithmetic Transport.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Exact ternary transport, sparse endpoint certificates, and GI proof-gap checks.
Universal Collatz remains OPEN. Standard library; local Ramanujan, Lambda, GI.
"""
import argparse, collections, hashlib, itertools, json, math, random, time
from fractions import Fraction as F
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain, strict
from CornfieldLabs_Collatz_Spectral_Carry_Closure import cylinder, independent, odd_next, trajectory, compositions
import agent_gi_conjecture_generator as gi
VERSION='collatz-omega-z-1'
M=32768
BETA0=F(317,200)
BETAS=(F(8,5),F(13,8),F(41,25))

def need(ok,msg):
    if not ok:raise ValueError(msg)

def affine(w):
    S=B=0
    for a in w:
        need(type(a) is int and a>=1,'positive valuation required')
        B=3*B+(1<<S);S+=a
    return S,B

def endpoint_residue(w):
    S,B=affine(w);q=3**len(w)
    return B*pow(1<<S,-1,q)%q

def residue_direct(w):
    # Independent backwards-denominator expansion.
    q=3**len(w);z=0;s=0
    for i,a in enumerate(reversed(w)):
        s+=a;z=(z+3**i*pow(2,-s,q))%q
    return z

def reverse_word(y,w):
    if type(y) is not int or y<1 or not y&1:return None
    x=y
    for a in reversed(w):
        x,r=divmod((x<<a)-1,3)
        if r or x<=0 or not x&1:return None
    return x

def entropy_gap(beta):
    # h(beta)<log2(3) iff the following integer comparison holds.
    p,q=beta.numerator,beta.denominator
    num=p**p;den=3**q*q**q*(p-q)**(p-q)
    need(num<den,'not an exponentially sparse slope')
    return F(num,den)

def bound(R,beta):
    need(type(R) is int and R>=1 and BETA0<beta<2,'bound domain')
    t=(beta.numerator*R)//beta.denominator
    q=3**R;card=math.comb(t,R)
    mass=F(t+1-BETA0*R,t+1-R)
    density=F(card,q);unit_density=min(F(1),density*F(3,2))
    gap=entropy_gap(beta)
    # Independent exact exponential bound for beta=p/q0.
    need(F(card,q)**beta.denominator<=gap**R,'entropy cardinality bound')
    return dict(R=R,beta=str(beta),threshold=t,word_count=card,
                haar_density_upper=str(density),unit_density_upper=str(unit_density),
                endpoint_mass_lower=str(mass),unit_tv_lower=str(max(F(0),mass-unit_density)))

def support_sets(R,beta):
    t=int(beta*R);q=3**R;seen=set();count=0
    for s in range(R,t+1):
        for w in compositions(s,R):
            count+=1;z=endpoint_residue(w);need(z%3!=0,'nonunit endpoint')
            if R<=8:need(z==residue_direct(w),'independent residue mismatch')
            seen.add(z)
    need(count==math.comb(t,R),'word count mismatch')
    return seen,count

def finite_mass(w,R,beta):
    N=len(w);need(N>=R,'not enough valuations');t=int(beta*R)
    ss=[sum(w[i:i+R]) for i in range(N-R+1)];K=len(ss)
    actual=sum(s<=t for s in ss)
    lower=max(F(0),F((t+1)*K-sum(ss),t+1-R))
    need(actual>=lower,'mass inequality')
    need(sum(ss)<=R*sum(w),'sliding sum accounting')
    return actual,lower

def rational_periodic(w,Mmod,reps):
    """Negative rational periodic word and a positive lift agreeing modulo Mmod
    for a prescribed finite horizon. No claim about its later orbit."""
    S,B=affine(w);D=(1<<S)-3**len(w)
    need(D<0 and math.gcd(D,6)==1 and Mmod%2==0,'expanding periodic word required')
    x=F(B,D);need(x<0,'negative fixed point')
    mod=Mmod<<(S*reps)
    n=(x.numerator*pow(x.denominator,-1,mod))%mod
    if n==0:n+=mod
    need(n>0 and n&1,'positive odd lift');start=n;y=x
    for a in w*reps:
        # Rational parity and exact valuation, denominator odd.
        q=3*y+1;need(q.denominator&1 and q.numerator%(1<<a)==0 and (q.numerator>>a)&1,'rational branch mismatch')
        y=q/(1<<a);n,b=odd_next(n);need(a==b,'lift branch mismatch')
        need((n*y.denominator-y.numerator)%Mmod==0,'lift modular mismatch')
    need(y==x and n>start,'period/expansion mismatch')
    return dict(word=list(w),modulus=Mmod,repetitions=reps,negative_fixed_point=str(x),positive_lift_bits=start.bit_length(),operations=len(w)*reps)

def narrow_cycle(w):
    """Exact positive rational-cycle control. A primitive cycle contained in
    one multiplicative octave has gcd(D,B)=1, hence cannot be integral
    (except the fixed point 1). Returns None outside the tested class."""
    k=len(w);S,B=affine(w);D=(1<<S)-3**k
    if D<=0:return None
    x=F(B,D);xs=[x]
    for a in w[:-1]:xs.append((3*xs[-1]+1)/(1<<a))
    need((3*xs[-1]+1)/(1<<w[-1])==x,'rational cycle closure')
    if len(set(xs))!=k or max(xs)>=2*min(xs) or min(xs)<1:return None
    ranked=sorted(xs);i=xs.index(ranked[0]);j=xs.index(ranked[1]);u=w[i:]+w[:i];v=w[j:]+w[:j]
    h=sum(a==2 for a in w);need(all(a in (1,2) for a in w) and math.gcd(h,k)==1,'rank rotation')
    lookup=dict(zip(xs,w))
    for r,y in enumerate(ranked):
        a=lookup[y];need((3*y+1)/(1<<a)==ranked[(r+h)%k],'rank transport')
        need(a==1+int(r+h>=k),'rank carry')
    diffs=[t for t in range(k) if u[t]!=v[t]]
    need(len(diffs)==2 and diffs[1]==diffs[0]+1 and u[diffs[0]:diffs[1]+1]==tuple(reversed(v[diffs[0]:diffs[1]+1])),'adjacent interchange')
    _,bu=affine(u);_,bv=affine(v);gap=abs(bu-bv);reduced=gap
    while reduced%2==0:reduced//=2
    while reduced%3==0:reduced//=3
    need(reduced==1 and math.gcd(D,B)==1 and D>1,'octave denominator obstruction')
    return dict(word=list(w),D=D,gcd=math.gcd(D,B),min=str(min(xs)),max=str(max(xs)),swapped_positions=diffs,numerator_gap=gap)


def gi_jobs():
    return {
      'affine_transport':({'kind':'algebra','variables':['A','B','x','D'],'relation':'=','expression':'(- (+ (* 3 (+ (* A x) B)) D) (+ (* 3 A x) (* 3 B) D))'},'PROVED'),
      'growth_ceiling_polynomial':({'kind':'real','coefficients':[str(-M),'1'],'domain':{'kind':'ray','lower':str(M)}},'PROVED'),
      'unrepaired_implication':({'kind':'logic','axioms':['(implies BadOrbit SingularLimit)'],'goal':'(not BadOrbit)'},'DISPROVED'),
      'conditional_closure':({'kind':'logic','axioms':['(implies BadOrbit SingularLimit)','(not SingularLimit)'],'goal':'(not BadOrbit)'},'PROVED')}

def audit(seed):
    rng=random.Random(seed);counts=collections.Counter();caps=[];sets={};controls=[]
    need((3*M+1)**200<(1<<317)*M**200,'mean ceiling failed')
    need(3**200<1<<317,'log bound failed')
    # Strong induction on first descent, small seeds only.
    for n in range(3,M,2):
        x=n
        for _ in range(10000):
            x,a=odd_next(x)
            if x<n:break
        need(x<n,'small seed first descent not proved');counts['small_odd_first_descents']+=1
    for beta in BETAS:
        for R in (1,2,4,8,16,32,64,128,256,512,1024,2048,4096):caps.append(bound(R,beta));counts['exact_cardinality_bounds']+=1
    beta=F(41,25)
    for R in range(1,13):
        z,c=support_sets(R,beta);sets[R]=z
        counts['enumerated_low_sum_words']+=c
        if R<=8:counts['independent_residue_replays']+=c
        controls.append(dict(R=R,words=c,distinct_residues=len(z),modulus=3**R,density=str(F(len(z),3**R))))
    # Two different affine implementations and exact inversion on positive endpoints.
    for i in range(2048):
        R=rng.randrange(1,33);w=tuple(rng.randrange(1,9) for _ in range(R));c=cylinder(w);r,y,S,P,B=independent(w)
        need((r,y,S,P,B)==(c['r'],c['y'],c['S'],c['P'],c['B']),'cylinder mismatch')
        need(endpoint_residue(w)==residue_direct(w)==y%P,'ternary transport mismatch')
        for t in (0,1,rng.randrange(1,1000)):
            n=r+(2<<S)*t;x=y+2*P*t
            need(reverse_word(x,w)==n and trajectory(n,R)[0]==list(w) and trajectory(n,R)[1][-1]==x,'positive inverse mismatch');counts['positive_inverse_checks']+=1
        # Exact iff for arbitrary positive odd endpoints.
        x=rng.randrange(1,1<<40)|1;n=reverse_word(x,w)
        need((n is not None)==(x%P==y%P),'residue/inverse iff mismatch');counts['arbitrary_endpoint_checks']+=1
        counts['cylinder_checks']+=1
    for i in range(4096):
        n=(1<<127)|rng.getrandbits(127)|1;w,xs=trajectory(n,64)
        for R in (1,2,4,8,12):
            finite_mass(w,R,beta);counts['window_mass_checks']+=1
            for j in range(R,len(xs)):
                ss=sum(w[j-R:j]);z=xs[j]%(3**R)
                if ss<=int(beta*R):
                    need(z in sets[R],'actual low-sum endpoint absent');counts['actual_low_sum_endpoint_checks']+=1
        # At each genuine non-descent prefix, exact integer mean ceiling.
        S=0
        for j,a in enumerate(w,1):
            S+=a
            if xs[j]<n:break
            need(200*S<317*j,'non-descent ceiling');counts['non_descent_prefix_checks']+=1
        counts['random_orbits']+=1
    # Every fixed modular resolution admits arbitrary finite expanding lifts.
    loops=[]
    for w in ((1,),(1,2),(1,1,2),(1,1,1,2),(1,2,1,2,1)):
        for modulus in (2*3,2**8*3**5,2**16*3**10,2**32*3**20):
            for reps in (1,8,64):
                c=rational_periodic(w,modulus,reps);loops.append(c);counts['negative_rational_lift_controls']+=1;counts['lifted_operations']+=c['operations']
    octave_examples=[]
    for k in range(2,13):
        for w in itertools.product((1,2),repeat=k):
            counts['octave_candidate_words']+=1;c=narrow_cycle(w)
            if c is not None:
                counts['primitive_narrow_rational_cycles']+=1
                if len(octave_examples)<8:octave_examples.append(c)
    reports={}
    for name,(job,expected) in gi_jobs().items():
        r=gi.solve_job(job);need(r['verdict']==expected and gi.verify_report(r,job),'GI report failed: '+name)
        reports[name]=r;counts['gi_verified_reports']+=1
        bad=json.loads(json.dumps(r));bad['verdict']='PROVED' if r['verdict']!='PROVED' else 'DISPROVED'
        bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'})
        need(not gi.verify_report(bad,job),'GI altered verdict accepted');counts['gi_tamper_rejections']+=1
    # Record source identity; replay must use the same local research versions.
    sources={}
    for name in (Path(__file__).name,'CornfieldLabs_Ramanujan_Protocol.py','CornfieldLabs_Collatz_Spectral_Carry_Closure.py','agent_gi_conjecture_generator.py'):
        p=Path(__file__).resolve().parent/name;sources[name]=hashlib.sha256(p.read_bytes()).hexdigest()
    return dict(version=VERSION,seed=seed,counts=dict(counts),bounds=caps,support_counts=controls,
        lifts=loops,octave_examples=octave_examples,gi_reports=reports,source_sha256=sources,
        scope='Exact sparse ternary endpoint theorem, single-octave cycle exclusion, and finite modular obstruction; GI logic abstraction only. Universal Collatz OPEN.')

def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='cmd',required=True)
    a=sp.add_parser('audit');a.add_argument('--seed',type=int,default=20261203);a.add_argument('--out',type=Path,required=True)
    v=sp.add_parser('verify');v.add_argument('file',type=Path);v.add_argument('--pin',required=True);a=p.parse_args();t=time.perf_counter()
    if a.cmd=='audit':
        need(not a.out.exists(),'refusing overwrite');r=audit(a.seed);rows,pin=chain([r]);a.out.write_text(json.dumps(dict(rows=rows,pin=pin),indent=2)+'\n')
        bad=json.loads(json.dumps(rows));bad[0]['payload']['counts']['random_orbits']+=1
        try:unchain(bad)
        except ValueError:print('Altered ledger rejected')
        else:raise ValueError('altered ledger accepted')
        print(json.dumps(r['counts'],indent=2));print('R | beta | Haar density upper | endpoint mass lower | unit TV lower')
        for c in r['bounds']:
            if c['R']>=32:print(c['R'],c['beta'],f"{float(F(c['haar_density_upper'])):.9g}",f"{float(F(c['endpoint_mass_lower'])):.9f}",f"{float(F(c['unit_tv_lower'])):.9f}")
        print('GI:',{k:v['verdict'] for k,v in r['gi_reports'].items()});print('PIN',pin)
    else:
        d=strict(a.file.read_bytes());rows,pin=unchain(d['rows']);need(pin==a.pin==d['pin'] and len(rows)==1,'pin mismatch')
        need(audit(rows[0]['seed'])==rows[0],'deterministic replay mismatch');print('PASS',pin)
    print('elapsed_seconds',time.perf_counter()-t)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Singularity_Exclusion.py
FILES['CornfieldLabs_Collatz_Singularity_Exclusion.py'] = r'''#!/usr/bin/env python3
"""CornfieldLabs Collatz Omega Infinity | Critical Arithmetic Extinction.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Exact critical backward cylinders, density counterexample, record controls,
cycle reserve bounds, and native Agent GI logic/algebra certificates.
Universal Collatz OPEN. See accompanying proof notes.
"""
import argparse, collections, hashlib, itertools, json, math, random, time
from fractions import Fraction as F
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain, strict
from CornfieldLabs_Collatz_Arithmetic_Transport import affine, endpoint_residue, odd_next, reverse_word, gi

VERSION='collatz-infinity-1'
def need(ok,msg):
    if not ok:raise ValueError(msg)

def critical(back):
    s=0;p=1
    for a in back:
        s+=a;p*=3
        if (1<<s)>p:return False
    return True

def critical_words(R):
    # Backwards order. The bit length gives floor(log2(3^j)) exactly.
    def walk(w,s,p):
        if len(w)==R:yield w;return
        p*=3;cap=p.bit_length()-1
        for a in range(1,cap-s+1):yield from walk(w+(a,),s+a,p)
    yield from walk((),0,1)

def residue(back):return endpoint_residue(tuple(reversed(back)))
def reserve(back):
    s=0;p=1;terms=[]
    for a in back:
        s+=a;p*=3;terms.append(F(p,1<<s))
    return terms[-1] if terms else F(1),sum(terms,F(0))/3

def inverse_arithmetic(y,back):
    # Final endpoint may even be even; after first inverse all states odd.
    x=y
    for a in back:
        x,r=divmod((x<<a)-1,3)
        need(r==0 and x>0 and x%2==1,'inverse mismatch')
    return x

def dense_witness(y,L):
    need(y>0 and y%3!=0,'unit required')
    x=y;back=[]
    for _ in range(L):
        a=next(a for a in range(1,7) if ((1<<a)*x)%9==4)
        x=((x<<a)-1)//3;back.append(a)
        need(x>0 and x%3==1,'unit inverse')
    # A negative fixed point followed by three a=2 steps becomes 5/32.
    # Prepending arbitrarily many a=1 steps leaves -1 unchanged.
    w=(2,2,2)+tuple(reversed(back));S,B=affine(w)
    z=F(B-3**len(w),1<<S)
    q=3**L
    need(z>0 and z.denominator>1 and (z.numerator-y*z.denominator)%q==0,'dense rational witness')
    # Choose k so the TOTAL (not all suffixes) satisfies critical slope.
    k=0
    while (1<<(S+k))>3**(len(w)+k):k+=1
    for j in (k,k+1,k+16):
        ww=(1,)*j+w;need((1<<sum(ww))<3**len(ww),'not critical total')
        mod=3**len(ww);need((endpoint_residue(ww)*z.denominator-z.numerator)%mod==0,'rational residue mismatch')
    return dict(unit=y,depth=L,rational=str(z),prefix=list(w),first_critical_ones=k)

def record_controls(n,steps):
    x=n;xs=[x];w=[];S=0;p=1;best=F(1);count=0;checked=0
    for j in range(1,steps+1):
        x,a=odd_next(x);w.append(a);xs.append(x);S+=a;p*=3
        ratio=F(p,1<<S)
        if ratio<=best:continue
        best=ratio;count+=1;back=tuple(reversed(w));need(critical(back),'record suffix not critical')
        mul,b=reserve(back);need(x==mul*n+b and 3*(x-n)>j,'real reserve')
        need(x%p==residue(back),'record residue mismatch')
        # Explicit separation: if m positive and 3m<=j, x cannot equal m mod 3^(3m).
        for m in (1,2,3,5,7,11,17):
            r=3*m
            if r<=j:
                need(x%3**r!=m%3**r,'record neighborhood not excluded');checked+=1
    return count,checked

def cycle_controls(w):
    k=len(w);S,B=affine(w);D=(1<<S)-3**k
    if D<=0:return None
    y=F(B,D);xs=[y];x=y
    for a in w:
        x=(3*x+1)/(1<<a);xs.append(x)
    need(xs[-1]==y,'cycle closure')
    # For each phase, the complete backward period has positive excess.
    max_run=0
    for j in range(k):
        back=tuple(w[(j-1-i)%k] for i in range(k))
        s=0;p=1;r=0
        for a in back:
            s+=a;p*=3
            if 1<<s>p:break
            r+=1
        need(r<k,'critical full cycle impossible')
        if r:
            mul,b=reserve(back[:r]);need(xs[j]==mul*xs[(j-r)%k]+b,'cycle reserve mismatch')
            need(3*(xs[j]-min(xs))>r,'cycle range reserve')
        max_run=max(max_run,r)
    # Real common-denominator proof: fixed point integral iff D divides B.
    integral=all(v.denominator==1 for v in xs)
    need(integral==(B%D==0),'integer cycle criterion mismatch')
    if integral:need(all(v==1 for v in xs),'nontrivial finite cycle discovered')
    return max_run,integral

def gi_jobs():
    return {
        'reserve_affine_step':({'kind':'algebra','variables':['p','x','b','q'],'relation':'=','expression':'(- (+ (* p (+ (* q x) 1)) b) (+ (* p q x) p b))'},'PROVED'),
        'null_set_does_not_exclude_limit':({'kind':'logic','axioms':['(implies Diverges CriticalLimit)','(not PositivePointInCriticalSet)'],'goal':'(not Diverges)'},'DISPROVED'),
        'cycle_separate_obligation':({'kind':'logic','axioms':['(implies Diverges CriticalLimit)','(not CriticalLimit)'],'goal':'(not NontrivialCycle)'},'DISPROVED'),
        'conditional_both_cases':({'kind':'logic','axioms':['(implies BadOrbit (or Diverges NontrivialCycle))','(implies Diverges CriticalLimit)','(not CriticalLimit)','(not NontrivialCycle)'],'goal':'(not BadOrbit)'},'PROVED')}

def audit(seed):
    rng=random.Random(seed);counts=collections.Counter();levels=[];previous={0};dense=[]
    for R in range(1,15):
        q=3**R;seen=set();nw=0;minimum=q
        for back in critical_words(R):
            need(critical(back),'generator bad word');z=residue(back);need(z>0 and z%3!=0,'unit residue required')
            need(z%(q//3) in previous,'not nested')
            x=inverse_arithmetic(z,back);mul,b=reserve(back)
            need(z==mul*x+b and 3*(z-x)>R,'positive reserve violation')
            # Independent direct inverse with odd endpoint when possible.
            yo=z if z%2 else z+q
            xx=reverse_word(yo,tuple(reversed(back)));need(xx==inverse_arithmetic(yo,back),'direct inverse disagreement')
            seen.add(z);nw+=1;minimum=min(minimum,z)
        need(-1%q in seen,'negative fixed point absent');need(minimum>F(R,3)+1,'small endpoint not excluded')
        levels.append(dict(R=R,words=nw,residues=len(seen),modulus=q,min_positive_residue=minimum,density=str(F(len(seen),q))))
        counts['critical_word_checks']+=nw;previous=seen
    # Explicit Cantor family: fixed two 1s then pairs 12 or 21.
    for pairs in range(1,11):
        ss=set()
        for bits in itertools.product((0,1),repeat=pairs):
            back=(1,1)+tuple(a for b in bits for a in ((1,2) if b==0 else (2,1)))
            need(critical(back),'Cantor family not critical');ss.add(residue(back))
        need(len(ss)==2**pairs,'Cantor prefix collision');counts['cantor_prefix_checks']+=len(ss)
    for L in range(1,7):
        q=3**L
        for y in range(1,q):
            if y%3==0:continue
            c=dense_witness(y,L);counts['dense_rational_witnesses']+=1
            if len(dense)<8:dense.append(c)
    for L in (16,32,64,128):
        for _ in range(64):
            y=rng.randrange(1,3**L)
            if y%3==0:y+=1
            dense_witness(y,L);counts['large_density_witnesses']+=1
    for n in range(1,32768,2):
        c,b=record_controls(n,48);counts['record_seeds']+=1;counts['record_checks']+=c;counts['excluded_neighborhood_checks']+=b
    for bits in (64,128,256,512):
        for _ in range(64):
            n=(1<<(bits-1))|rng.getrandbits(bits-1)|1;c,b=record_controls(n,96);counts['large_record_seeds']+=1;counts['record_checks']+=c;counts['excluded_neighborhood_checks']+=b
    # Varying seeds, not a single infinite positive orbit.
    lifts=[]
    for N in (16,64,256,1024,4096):
        n=(1<<(N+1))-1;x=n;b=N//2;q=3**b
        for j in range(1,N+1):
            x,a=odd_next(x);need(a==1 and x==3**j*(1<<(N+1-j))-1,'all-one lift')
            if j>=b:need(x%q==q-1,'negative limit lift')
        lifts.append(dict(N=N,seed_bits=n.bit_length(),modulus_exponent=b,tail_fraction=str(F(N-b+1,N))))
        counts['lift_steps']+=N
    for k in range(1,9):
        for w in itertools.product((1,2,3),repeat=k):
            counts['cycle_words']+=1;v=cycle_controls(w)
            if v is not None:
                counts['positive_rational_cycles']+=1;counts['integral_cycle_words']+=int(v[1]);counts['cycle_phase_checks']+=k
    reports={}
    for name,(job,expected) in gi_jobs().items():
        r=gi.solve_job(job);need(r['verdict']==expected and gi.verify_report(r,job),'GI '+name);reports[name]=r;counts['GI_verified']+=1
        bad=json.loads(json.dumps(r));bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'})
        need(not gi.verify_report(bad,job),'GI altered result accepted');counts['GI_forgery_rejections']+=1
    src={name:hashlib.sha256((Path(__file__).parent/name).read_bytes()).hexdigest() for name in (Path(__file__).name,'CornfieldLabs_Collatz_Arithmetic_Transport.py','CornfieldLabs_Collatz_Spectral_Carry_Closure.py','CornfieldLabs_Ramanujan_Protocol.py','agent_gi_conjecture_generator.py')}
    return dict(version=VERSION,seed=seed,counts=dict(counts),levels=levels,dense_examples=dense,lifts=lifts,gi_reports=reports,source_sha256=src,proof_status='OPEN; critical positive-integer extinction is not limit avoidance; general cycles remain open.')

def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='cmd',required=True);a=sp.add_parser('audit');a.add_argument('--out',type=Path,required=True);a.add_argument('--seed',type=int,default=20261203);v=sp.add_parser('verify');v.add_argument('file',type=Path);v.add_argument('--pin',required=True);a=p.parse_args();t=time.perf_counter()
    if a.cmd=='audit':
        need(not a.out.exists(),'no overwrite');r=audit(a.seed);rows,pin=chain([r]);a.out.write_text(json.dumps(dict(rows=rows,pin=pin),indent=2)+'\n');bad=json.loads(json.dumps(rows));bad[0]['payload']['counts']['record_seeds']+=1
        try:unchain(bad)
        except ValueError:print('Altered ledger rejected')
        else:raise ValueError('altered ledger accepted')
        print(json.dumps(r['counts'],indent=2));print('Critical sets:');print(json.dumps(r['levels'],indent=2));print('GI', {k:v['verdict'] for k,v in r['gi_reports'].items()});print('PIN',pin)
    else:
        d=strict(a.file.read_bytes());rows,pin=unchain(d['rows']);need(pin==a.pin==d['pin'] and len(rows)==1,'pin mismatch');need(audit(rows[0]['seed'])==rows[0],'replay mismatch');print('PASS',pin)
    print('elapsed_seconds',time.perf_counter()-t)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Dual_Arithmetic_Closure.py
FILES['CornfieldLabs_Collatz_Dual_Arithmetic_Closure.py'] = r'''#!/usr/bin/env python3
"""CornfieldLabs Collatz Omega | Dual Arithmetic Closure (research prototype).
Exact rational shadow and clustered-defect cycle certificates. Universal status OPEN.
Uses existing local arithmetic and Agent GI modules without modifying them.
"""
import argparse, collections, hashlib, itertools, json, math, random, time
from fractions import Fraction as F
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain, strict
from CornfieldLabs_Collatz_Arithmetic_Transport import affine, endpoint_residue, odd_next, gi
from CornfieldLabs_Collatz_Singularity_Exclusion import critical

def need(ok, msg):
    if not ok: raise ValueError(msg)

def v2(n):
    need(n!=0,'zero valuation');return (n&-n).bit_length()-1

def rational_next(x):
    need(x.denominator%2==1 and x.numerator%2==1,'not 2-adically odd')
    t=3*x+1;a=v2(t.numerator)
    need(a>=1 and t.denominator%2==1,'rational odd step');return t/(1<<a),a

def shadow(n,w,y):
    j=len(w);S,B=affine(w);p=3**j;d=1<<S
    need(d*y==p*n+B,'affine identity')
    z=F(B-p,d)
    need(y-z==F(p*(n+1),d),'shadow difference')
    need((y*z.denominator-z.numerator)%p==0,'ternary shadow')
    if S>v2(n+1):
        need(z.denominator==1<<(S-v2(n+1)),'exact denominator')
    H=max(abs(z.numerator),z.denominator)
    need(H*(n+1)>=1<<j,'height bound')
    if critical(tuple(reversed(w))):
        for h in (1,3):
            ww=(1,)*h+tuple(w);m=3**len(ww)
            need(critical(tuple(reversed(ww))),'critical extension')
            need((endpoint_residue(ww)*z.denominator-z.numerator)%m==0,'kernel extension')
    return z

def joint_shadow(n,w,y,future,b,t):
    j=len(w);s=sum(future);M=(1<<(s+1))*3**j
    z=F(b*y+M*t,b);a,c=z.numerator,z.denominator
    need(math.gcd(c,6)==1 and z!=y,'distinct rational shadow')
    need((c*y-a)%M==0,'joint congruence')
    xx=z;yy=y
    for v in future:
        xx,i=rational_next(xx); yy,k=odd_next(yy)
        need(i==k==v,'valuation word differs')
    H=max(abs(a),c)
    need(H*(y+1)>=M,'joint height')
    need(H*(n+1)>=1<<(j+s+1),'joint exponential height')
    return H

def cluster(u,k,tail):
    l=len(u);r=len(tail);s,B=affine(u);A=3**l;D=1<<s
    need(k>r>=1 and all(len(v)==l and sum(v)==s for v in tail),'bad blocks')
    need(any(v!=u for v in tail),'no defect')
    t=tuple(itertools.chain.from_iterable(tail));w=u*(k-r)+t
    L=sum(A**(k-1-i)*D**i for i in range(k))
    _,Bt=affine(t);_,B0=affine(u*r);delta=Bt-B0
    need(delta!=0,'intercept injectivity')
    S,C=affine(w);den=(1<<S)-3**len(w)
    need(den==(D-A)*L,'denominator factorization')
    need(C==B*L+D**(k-r)*delta,'intercept factorization')
    if den<=0:return None
    integral=C%den==0
    exact_exclusion=delta%L!=0
    height_exclusion=abs(delta)<L
    need(not (integral and exact_exclusion),'divisibility obstruction')
    need(not height_exclusion or exact_exclusion,'height obstruction')
    if integral:
        x=C//den;y=x
        for a in w:
            y,b=odd_next(y);need(a==b,'actual cycle word')
        need(y==x,'actual closure')
    return integral,exact_exclusion,height_exclusion

def single_valuation(u,k,d):
    s,B=affine(u);w=u*k;need(w[-1]+d>=1 and d!=0,'invalid defect');w=w[:-1]+(w[-1]+d,)
    S,C=affine(w);den=(1<<S)-3**len(w)
    if den<=0:return None
    # In positive cycles D_cycle divides B*(2^|d|-1).
    obstruction=B*((1<<abs(d))-1)%den!=0
    integral=C%den==0
    need(not(integral and obstruction),'single valuation defect obstruction')
    return integral,obstruction

def block_ceiling(l):
    A=3**l;s=A.bit_length();D=1<<s
    B=3**(l-1)+(1<<(s-l+1))*(3**(l-1)-2**(l-1))
    return F(B,D-A)

def block_controls(rng,c):
    ceilings=[block_ceiling(l) for l in range(1,29)]
    M=max(int(z) for z in ceilings)
    for n in range(3,M+1,2):
        x=n
        for j in range(10000):
            x,a=odd_next(x)
            if x<n:break
        need(x<n,'finite first descent not verified');c['block_ceiling_first_descents']+=1
    for l in range(1,29):
        Q=block_ceiling(l);A=3**l
        for _ in range(128):
            w=[rng.randrange(1,9) for _ in range(l)];S,B=affine(w);D=1<<S
            if D<=A:continue
            Bmax=3**(l-1)+(1<<(S-l+1))*(3**(l-1)-2**(l-1))
            need(B<=Bmax and F(B,D-A)<=Q,'uniform block equilibrium')
            c['block_equilibrium_checks']+=1
    return {str(l):str(z) for l,z in enumerate(ceilings,1)}

def gi_jobs():
    return {
      'factorization_step':({'kind':'algebra','variables':['D','A','L','B','e'],'relation':'=','expression':'(- (+ (* D (+ (* B L) e)) (* B A)) (+ (* B (+ (* D L) A)) (* D e)))'},'PROVED'),
      'finite_height_does_not_prove_convergence':({'kind':'logic','axioms':['(implies Diverges UnboundedShadowHeight)','(implies NontrivialCycle (not ClusterExcluded))'],'goal':'(not (or Diverges NontrivialCycle))'},'DISPROVED'),
      'conditional_closure':({'kind':'logic','axioms':['(implies BadOrbit (or Diverges NontrivialCycle))','(implies Diverges UnboundedShadowHeight)','(not UnboundedShadowHeight)','(implies NontrivialCycle (not ClusterExcluded))','ClusterExcluded'],'goal':'(not BadOrbit)'},'PROVED')}

def audit(seed):
    rng=random.Random(seed);c=collections.Counter();examples=[]
    seeds=list(range(1,8192,2))+[(1<<(b-1))|rng.getrandbits(b-1)|1 for b in (64,128,256) for _ in range(128)]
    for n in seeds:
        x=n;w=[];S=0;p=1;best=F(1);c['seeds']+=1
        for j in range(1,65):
            x,a=odd_next(x);w.append(a);S+=a;p*=3;c['odd_steps']+=1
            need((x+1)*(1<<j)<=(n+1)*p,'growth ceiling')
            ratio=F(p,1<<S)
            if ratio<=best:continue
            best=ratio;c['strict_records']+=1
            z=shadow(n,tuple(w),x);c['canonical_shadow_checks']+=1
            if S>v2(n+1):c['exact_even_denominator_checks']+=1
            if len(examples)<8 and z.denominator>1:examples.append(dict(n=n,j=j,y=x,z=str(z)))
            f=[];y=x
            for _ in range(4):y,a=odd_next(y);f.append(a)
            joint_shadow(n,tuple(w),x,tuple(f),rng.choice((5,7,11)),rng.choice((-1,1,2)));c['joint_shadow_checks']+=1
    groups=collections.defaultdict(list)
    for l in range(1,5):
        for u in itertools.product((1,2,3,4),repeat=l):groups[l,sum(u)].append(u)
    for (l,s),g in groups.items():
        if len(g)<2:continue
        for u in g:
            for _ in range(24):
                r=rng.randrange(1,4);k=r+rng.randrange(1,13);tail=tuple(rng.choice(g) for _ in range(r))
                if all(v==u for v in tail):continue
                c['cluster_words']+=1;res=cluster(u,k,tail)
                if res is not None:
                    c['positive_cluster_candidates']+=1;c['cluster_integral']+=int(res[0]);c['cluster_divisibility_excluded']+=int(res[1]);c['cluster_height_excluded']+=int(res[2])
    for g in groups.values():
        for u in g:
            for k in range(2,10):
                for d in (-2,-1,1,2,3):
                    if u[-1]+d<1:continue
                    c['single_valuation_words']+=1;res=single_valuation(u,k,d)
                    if res is not None:
                        c['positive_single_valuation_candidates']+=1;c['single_valuation_integral']+=int(res[0]);c['single_valuation_excluded']+=int(res[1])
    # Explicit adjacent swap in one otherwise identical equal-sum block.
    for u in ((1,2),(2,3),(1,3),(3,4),(2,4),(2,1,3)):
        v=(u[1],u[0])+u[2:]
        for k in (2,3,4,8,16,32,64,128):
            res=cluster(u,k,(v,))
            if res is not None:need(res[1],'adjacent swap must exclude');c['unbounded_family_controls']+=1
    ceilings=block_controls(rng,c)
    reports={}
    for name,(job,expected) in gi_jobs().items():
        report=gi.solve_job(job);need(report['verdict']==expected and gi.verify_report(report,job),'GI '+name);reports[name]=report;c['GI_verified']+=1
        bad=json.loads(json.dumps(report));bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});need(not gi.verify_report(bad,job),'GI forgery accepted');c['GI_forgery_rejections']+=1
    names=(Path(__file__).name,'CornfieldLabs_Collatz_Arithmetic_Transport.py','CornfieldLabs_Collatz_Singularity_Exclusion.py','CornfieldLabs_Collatz_Spectral_Carry_Closure.py','CornfieldLabs_Ramanujan_Protocol.py','agent_gi_conjecture_generator.py')
    return dict(seed=seed,counts=dict(c),block_ceilings=ceilings,examples=examples,GI=reports,source_sha256={n:hashlib.sha256(Path(__file__).with_name(n).read_bytes()).hexdigest() for n in names},proof_status='OPEN: bounded-height synchronized shadows and clustered defects excluded only within stated hypotheses')

def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='cmd',required=True);a=sp.add_parser('audit');a.add_argument('--out',type=Path,required=True);a.add_argument('--seed',type=int,default=20261203);v=sp.add_parser('verify');v.add_argument('file',type=Path);v.add_argument('--pin',required=True);a=p.parse_args();t=time.perf_counter()
    if a.cmd=='audit':
        need(not a.out.exists(),'no overwrite');r=audit(a.seed);rows,pin=chain([r]);a.out.write_text(json.dumps(dict(rows=rows,pin=pin),indent=2)+'\n');bad=json.loads(json.dumps(rows));bad[0]['payload']['counts']['seeds']+=1
        try:unchain(bad)
        except ValueError:print('Altered ledger rejected')
        else:raise ValueError('altered ledger accepted')
        print(json.dumps(r['counts'],indent=2));print('GI', {k:v['verdict'] for k,v in r['GI'].items()});print('PIN',pin)
    else:
        d=strict(a.file.read_bytes());rows,pin=unchain(d['rows']);need(pin==a.pin==d['pin'] and len(rows)==1,'pin mismatch');need(audit(rows[0]['seed'])==rows[0],'replay mismatch');print('PASS',pin)
    print('elapsed_seconds',time.perf_counter()-t)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Adaptive_Equilibrium.py
FILES['CornfieldLabs_Collatz_Adaptive_Equilibrium.py'] = r'''#!/usr/bin/env python3
"""Adaptive Equilibrium | exact suffix-reserve and block certificates.
Research prototype; universal Collatz remains OPEN. Standard library plus local
Ramanujan, Carry Closure and Agent GI modules. No prior files are modified.
"""
import argparse, collections, hashlib, itertools, json, math, random, time
from fractions import Fraction as F
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain, strict
from CornfieldLabs_Collatz_Spectral_Carry_Closure import cylinder, independent, odd_next
import agent_gi_conjecture_generator as gi


def need(ok, message):
    if not ok: raise ValueError(message)


def affine(w):
    s=b=0
    for a in w:
        need(type(a) is int and a>=1, 'invalid valuation')
        b=3*b+(1<<s);s+=a
    return 3**len(w),b,1<<s


def reserve(w):
    """Return product P, sum M of nonempty suffix products, and exact envelope.
    envelope = max_r (r+1)^2 * suffix_product; no floating point.
    """
    p=1;s=0;m=F(0);h=F(0)
    for r,a in enumerate(reversed(w),1):
        need(type(a) is int and a>=1,'bad valuation')
        p*=3;s+=a;q=F(p,1<<s);m+=q;h=max(h,(r+1)**2*q)
    return F(p,1<<s),m,h


def fixed_point(w):
    A,B,D=affine(w)
    return F(B,D-A) if D>A else None


def reset_block(length):
    """Least total S with 2^S >= 3^length (length+1)^2."""
    need(type(length) is int and length>=1,'length')
    target=3**length*(length+1)**2
    S=(target-1).bit_length()
    return (1,)*(length-1)+(S-length+1,)


def endpoint_test(n,w,y):
    A,B,D=affine(w);p,m,h=reserve(w)
    need(D*y==A*n+B,'direct trajectory')
    need(F(A,D)==p and F(B,D)==m/3,'suffix affine identity')
    need(y==n*p+m/3,'exact endpoint')
    need(m>=p and y<=F(n+1)*m,'mass lower bound')
    need(m<F(3,4)*h or len(w)==0,'summable envelope')
    if h<=16 and n*p<1:
        need(y in (1,3),'small endpoint')
        if y==3:
            z,a=odd_next(y);need(z==5,'3->5');z,a=odd_next(z);need(z==1,'5->1')
        return True
    return False


def cycle_test(w):
    A,B,D=affine(w)
    if D<=A:return None
    x=F(B,D-A);v=x
    p,m,h=reserve(w)
    need(x==m/(3*(1-p)),'cycle mass identity')
    need(math.gcd(x.denominator,6)==1,'denominator coprime')
    for a in w:
        z=3*v+1;need((z.numerator&-z.numerator).bit_length()-1==a,'rational exact valuation');v=z/(1<<a)
    need(v==x,'rational closure')
    # A phase with all suffix products <= (3/4)^r has cycle value <= 1.
    s=0;strong=True
    for r,a in enumerate(reversed(w),1):
        s+=a;strong &= s>=2*r
    if strong:
        need(x<=1,'geometric suffix cycle bound')
        if x.denominator==1:need(x==1 and all(a==2 for a in w),'integer cycle must be trivial')
    return x.denominator==1,strong


def audit(seed):
    rng=random.Random(seed);c=collections.Counter();examples=[];reset=[]
    # Finite controls on actual positive integers; every orbit is replayed directly.
    starts=list(range(1,4096,2))+[(1<<(b-1))|rng.getrandbits(b-1)|1 for b in (64,128,256) for _ in range(96)]
    for n in starts:
        x=n;w=[];c['actual_starts']+=1
        # O(k^2) exact suffix checks only at sampled endpoints, not at all steps.
        mass=F(0);p=F(1)
        for k in range(1,97):
            x,a=odd_next(x);w.append(a);q=F(3,1<<a);mass=q*(mass+1);p*=q
            need(x==p*n+mass/3,'online mass recurrence');c['online_identity_checks']+=1
            if k in (1,2,4,8,16,32,64,96):
                hit=endpoint_test(n,w,x);c['independent_suffix_checks']+=1
                c['small_endpoint_certificates']+=int(hit)
                if hit and n>1 and len(examples)<8:examples.append(dict(n=n,k=k,y=x))
    # A critical-average formal sequence with arbitrarily long expanding runs.
    # Every finite prefix exists; no one fixed positive integer realizes all of it.
    w=()
    for L in (1,2,4,8,16,32,64,128,256,512):
        block=reset_block(L);w+=block;A,B,D=affine(w);p,m,h=reserve(w)
        need(h<=1 and p*(len(w)+1)**2<=1,'power law suffix certificate')
        need(m<F(3,4),'mass envelope')
        r,y,S,_,_=independent(w);z=cylinder(w)
        need((r,y,S)==(z['r'],z['y'],z['S']),'independent finite realization')
        need(4*r>=3*(len(w)+1)**2,'realization lower bound')
        need(D*y==A*r+B,'exact finite realization')
        # At every reset endpoint the block ceiling is below 1, as is the full-prefix ceiling.
        need(fixed_point(block)<1 and fixed_point(w)<1,'contracting reset fixed point')
        reset.append(dict(block_length=L,total_length=len(w),total_valuation=S,least_start_bits=r.bit_length(),endpoint_bits=y.bit_length()))
        c['formal_reset_certificates']+=1
    # Contracting blocks with an arbitrary (variable-length) partition.
    for _ in range(1024):
        w=tuple(rng.randrange(1,7) for _ in range(rng.randrange(1,17)))
        E=fixed_point(w)
        if E is None:continue
        r,y,S,_,_=independent(w);A,B,D=affine(w)
        for t in (0,1,17):
            x=r+(2<<S)*t;v=y+2*A*t
            need(v==F(A,D)*x+(1-F(A,D))*E,'block equilibrium identity')
            C=max(1,(E.numerator+E.denominator-1)//E.denominator)
            if x>C:need(v<x,'strict integer descent above ceiling')
            else:need(v<=C,'invariant finite region')
            c['variable_block_checks']+=1
    # Cycle audit uses exact rational cycles, not a finite search promoted to a theorem.
    for k in range(1,8):
        for w in itertools.product((1,2,3,4),repeat=k):
            z=cycle_test(w);c['cycle_words']+=1
            if z is not None:
                c['positive_rational_cycles']+=1;c['integral_cycle_words']+=int(z[0]);c['strong_suffix_cycle_controls']+=int(z[1])
    jobs={
        'affine_equilibrium_identity':({'kind':'algebra','variables':['A','D','B','x','E'],'relation':'=','expression':'(- (+ (* A x) (* (- D A) E)) (+ (* D E) (* A (- x E))))'},'PROVED'),
        'bounded_partition_without_existence':({'kind':'logic','axioms':['(implies HasBoundedPartition Converges)'],'goal':'Converges'},'DISPROVED'),
        'conditional_suffix_closure':({'kind':'logic','axioms':['(implies HasGoodEndpoints ReachesSmall)','(implies ReachesSmall Converges)','HasGoodEndpoints'],'goal':'Converges'},'PROVED')}
    reports={}
    for name,(job,want) in jobs.items():
        report=gi.solve_job(job);need(report['verdict']==want and gi.verify_report(report,job),'GI '+name);reports[name]=report;c['GI_verified']+=1
        bad=json.loads(json.dumps(report));bad['verdict']='DISPROVED' if want=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'})
        need(not gi.verify_report(bad,job),'GI tamper');c['GI_tamper_rejections']+=1
    files=(Path(__file__).name,'CornfieldLabs_Ramanujan_Protocol.py','CornfieldLabs_Collatz_Spectral_Carry_Closure.py','agent_gi_conjecture_generator.py')
    return dict(seed=seed,counts=dict(c),reset=reset,examples=examples,GI=reports,source_sha256={f:hashlib.sha256(Path(__file__).with_name(f).read_bytes()).hexdigest() for f in files},proof_status='OPEN: adaptive partitions and good suffix endpoints are sufficient, not established for every positive orbit')


def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='cmd',required=True)
    a=sp.add_parser('audit');a.add_argument('--out',type=Path,required=True);a.add_argument('--seed',type=int,default=20261203)
    v=sp.add_parser('verify');v.add_argument('file',type=Path);v.add_argument('--pin',required=True);a=p.parse_args();start=time.perf_counter()
    if a.cmd=='audit':
        need(not a.out.exists(),'no overwrite');r=audit(a.seed);rows,pin=chain([r]);a.out.write_text(json.dumps(dict(rows=rows,pin=pin),indent=2)+'\n')
        bad=json.loads(json.dumps(rows));bad[0]['payload']['counts']['actual_starts']+=1
        try:unchain(bad)
        except ValueError:print('Altered ledger rejected')
        else:raise ValueError('altered ledger accepted')
        print(json.dumps(r['counts'],indent=2));print('RESET',json.dumps(r['reset']));print('GI',{k:v['verdict'] for k,v in r['GI'].items()});print('PIN',pin)
    else:
        d=strict(a.file.read_bytes());rows,pin=unchain(d['rows']);need(pin==a.pin==d['pin'] and len(rows)==1,'pin mismatch');need(audit(rows[0]['seed'])==rows[0],'replay mismatch');print('PASS',pin)
    print('elapsed_seconds',time.perf_counter()-start)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Spectral_Memory_Collapse.py
FILES['CornfieldLabs_Collatz_Spectral_Memory_Collapse.py'] = r'''#!/usr/bin/env python3
"""Spectral Memory Collapse: interval packing and normalized reserve growth.
Exact finite audits plus native Agent GI logic checks. Universal Collatz OPEN.
"""
import argparse, collections, hashlib, itertools, json, math, random, time
from fractions import Fraction as F
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain, strict
from CornfieldLabs_Collatz_Spectral_Carry_Closure import odd_next, independent
from CornfieldLabs_Collatz_Adaptive_Equilibrium import affine
import agent_gi_conjecture_generator as gi


def need(ok, msg):
    if not ok: raise ValueError(msg)


def packing(word, endpoints, R, beta=F(13,8), cyclic=False, d=1):
    """Verify exact interval-packing inequalities on distinct integer states.
    For rational cycles, endpoints are numerators after a common scaling d.
    word consists of the exact valuations; recurrence is 2^a z'=3z+d.
    """
    N=len(word); need(N>0 and R>=1,'length')
    need(len(endpoints)==N+int(not cyclic),'state count')
    if not cyclic: need(R<=N,'window length')
    need(len(set(endpoints))==len(endpoints),'distinct states')
    L=(beta.numerator*R)//beta.denominator; mod=3**R
    if cyclic:
        def get(i): return word[i%N]
        ends=range(N); total=R*sum(word)
    else:
        def get(i): return word[i]
        ends=range(R,N+1);total=R*sum(word)
    K=len(ends); good=0; residues=set(); cost=0
    for j in ends:
        w=tuple(get(i) for i in range(j-R,j)); S=sum(w);cost+=S
        if S>L: continue
        good+=1; A,B,D=affine(w); y=endpoints[j]
        start=endpoints[(j-R)%N] if cyclic else endpoints[j-R]
        need(D*y==A*start+d*B,'exact window identity')
        r=(d*B*pow(D,-1,mod))%mod
        need(y%mod==r,'ternary residue');residues.add(r)
    W=max(endpoints)-min(endpoints)
    upper=math.comb(L,R)*(W//mod+1) if L>=R else 0
    lower=max(0,K-total//(L+1))
    need(cost<=total and (not cyclic or cost==total),'valuation budget')
    need(lower<=good<=upper,'interval packing')
    need(len(residues)<=math.comb(L,R) if L>=R else not residues,'composition bound')
    return lower,good,upper


def memory_check(n,w,xs):
    p=F(1); m=F(0); rmin=F(1); C=F(1); harmonic=F(0); ratios=[F(1)]
    for j,a in enumerate(w,1):
        q=F(3,1<<a);p*=q;m=q*(1+m)
        r=p/(j+1);rmin=min(rmin,r);C=max(C,r/rmin);ratios.append(r)
        harmonic+=F(1,j)
        need(xs[j]==n*p+m/3,'memory identity')
        need(xs[j]<=C*(j+1)*(n+harmonic/3),'normalized memory bound')
        if j in (8,32,64):
            brute=max(ratios[b]/ratios[a] for b in range(j+1) for a in range(b+1))
            need(C==brute,'independent normalized reserve')
    return C


def audit(seed):
    rng=random.Random(seed); c=collections.Counter(); examples=[]
    # Exact arithmetic constants used in the finite corollary.
    need(100**5<256*33**5,'valuation bound 8/5')
    need(F(13,5)**13*F(5,8)**8<F(74,25)**8,'binomial growth base')
    for n in range(3,33,2):
        x=n; steps=0
        while x!=1:
            x,_=odd_next(x);steps+=1;need(steps<1000,'small state check')
        c['small_states_reaching_one']+=1
    starts=list(range(1,2048,2))+[(1<<127)|rng.getrandbits(127)|1 for _ in range(256)]
    for n in starts:
        x=n;w=[];xs=[x];seen={x};prefix=0;c['actual_starts']+=1
        for _ in range(96):
            x,a=odd_next(x);w.append(a);xs.append(x)
            if prefix==len(w)-1 and x not in seen:prefix+=1
            seen.add(x)
        memory_check(n,w,xs);c['memory_steps']+=len(w);c['independent_memory_replays']+=3
        if prefix:
            for R in (1,2,4,8,16,32):
                if R>prefix:continue
                lo,good,hi=packing(w[:prefix],xs[:prefix+1],R)
                c['integer_interval_checks']+=1;c['positive_lower_bounds']+=int(lo>0)
    # All finite prescribed expanding words are realized by actual odd starts.
    # These include severe bursts and test that no finite horizon controls them.
    for L in (8,16,32,64,128,256):
        for trial in range(32):
            w=tuple(1 if rng.randrange(4)<3 else 2 for _ in range(L))
            # Use a sufficiently large starting representative, but replay each step.
            r,_,S,A,B=independent(w);n=r+(2<<S)*(1<<L);x=n;xs=[x]
            for a in w:
                x,b=odd_next(x);need(a==b,'prescribed valuation');xs.append(x)
            c['constructed_actual_segments']+=1;c['constructed_operations']+=L
            need(len(set(xs))==len(xs),'distinct constructed states')
            for R in (1,2,4,8,16,32):
                if R>L:continue
                lo,good,hi=packing(w,xs,R);c['integer_interval_checks']+=1;c['positive_lower_bounds']+=int(lo>0)
            if trial==0:
                C=memory_check(n,w,xs);examples.append(dict(length=L,start_bits=n.bit_length(),C_bit_length_difference=C.numerator.bit_length()-C.denominator.bit_length()))
    # Rational cycle controls: integer numerators of a fixed common denominator.
    # They are NOT positive integer cycles unless denominator is one.
    for k in range(1,7):
        for w in itertools.product((1,2,3,4),repeat=k):
            A,B,D=affine(w);c['cycle_words']+=1
            if D<=A:continue
            f=F(B,D-A);d=f.denominator;z=f.numerator;zs=[]
            for a in w:
                zs.append(z);t=3*z+d
                need(t%(1<<a)==0 and (t>>a)&1,'exact rational valuation');z=t>>a
            need(z==zs[0],'cycle closure');c['positive_rational_words']+=1
            if len(set(zs))!=k:continue
            c['primitive_rational_cycles']+=1;c['integral_primitive_words']+=int(d==1)
            for R in (1,2,4,8):
                lo,good,hi=packing(w,zs,R,cyclic=True,d=d);c['cyclic_interval_checks']+=1;c['positive_cyclic_lower_bounds']+=int(lo>0)
    jobs={
      'memory_transport_algebra':({'kind':'algebra','variables':['q','n','P','M'],'relation':'=','expression':'(- (* q (+ (* 3 n P) M 1)) (+ (* 3 n q P) (* q (+ M 1))))'},'PROVED'),
      'necessary_growth_not_convergence':({'kind':'logic','axioms':['(implies Diverges HasBursts)','(implies Cycle HasSpan)'],'goal':'(and (not Diverges) (not Cycle))'},'DISPROVED'),
      'conditional_two_case_closure':({'kind':'logic','axioms':['(implies Diverges HasBursts)','(implies Cycle HasSpan)','(not HasBursts)','(not HasSpan)'],'goal':'(and (not Diverges) (not Cycle))'},'PROVED')}
    reports={}
    for name,(job,want) in jobs.items():
        report=gi.solve_job(job);need(report['verdict']==want and gi.verify_report(report,job),'GI '+name);reports[name]=report;c['GI_verified']+=1
        bad=json.loads(json.dumps(report));bad['verdict']='DISPROVED' if want=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'})
        need(not gi.verify_report(bad,job),'GI tamper');c['GI_tamper_rejections']+=1
    files=(Path(__file__).name,'CornfieldLabs_Ramanujan_Protocol.py','CornfieldLabs_Collatz_Spectral_Carry_Closure.py','CornfieldLabs_Collatz_Adaptive_Equilibrium.py','agent_gi_conjecture_generator.py')
    alpha=math.log2(3);kap=math.log(3)/(alpha*math.log(alpha)-(alpha-1)*math.log(alpha-1))
    return dict(seed=seed,counts=dict(c),examples=examples,exponents_display=dict(kappa=kap,burst=kap-1,finite_span=math.log(3)/math.log(74/25)),GI=reports,source_sha256={f:hashlib.sha256(Path(__file__).with_name(f).read_bytes()).hexdigest() for f in files},proof_status='OPEN: interval packing and necessary memory bursts do not exclude all divergence or all cycles')


def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='cmd',required=True)
    a=sp.add_parser('audit');a.add_argument('--out',type=Path,required=True);a.add_argument('--seed',type=int,default=20261203)
    v=sp.add_parser('verify');v.add_argument('file',type=Path);v.add_argument('--pin',required=True);a=p.parse_args();start=time.perf_counter()
    if a.cmd=='audit':
        need(not a.out.exists(),'no overwrite');r=audit(a.seed);rows,pin=chain([r]);a.out.write_text(json.dumps(dict(rows=rows,pin=pin),indent=2)+'\n')
        bad=json.loads(json.dumps(rows));bad[0]['payload']['counts']['actual_starts']+=1
        try:unchain(bad)
        except ValueError:print('Altered ledger rejected')
        else:raise ValueError('altered ledger accepted')
        print(json.dumps(r['counts'],indent=2));print('EXAMPLES',json.dumps(r['examples']));print('EXPONENTS',r['exponents_display']);print('GI',{k:v['verdict'] for k,v in r['GI'].items()});print('PIN',pin)
    else:
        d=strict(a.file.read_bytes());rows,pin=unchain(d['rows']);need(pin==a.pin==d['pin'] and len(rows)==1,'pin mismatch');need(audit(rows[0]['seed'])==rows[0],'replay mismatch');print('PASS',pin)
    print('elapsed_seconds',time.perf_counter()-start)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Arithmetic_Burst_Extinction.py
FILES['CornfieldLabs_Collatz_Arithmetic_Burst_Extinction.py'] = r'''#!/usr/bin/env python3
"""Arithmetic Burst Extinction: constructive basin shadows, exact excursion laws.
Universal Collatz remains OPEN. Random formal words are not integer trajectories.
"""
import argparse, collections, hashlib, itertools, json, math, random, time
from fractions import Fraction as F
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain, strict
import agent_gi_conjecture_generator as gi

def need(ok,msg):
    if not ok: raise ValueError(msg)

def odd_next(x):
    v=3*x+1; a=(v&-v).bit_length()-1
    return v>>a,a

def affine(w):
    A,B,D=1,0,1
    for a in w:
        need(type(a) is int and a>=1,'valuation')
        A,B,D=3*A,3*B+D,D<<a
    return A,B,D

def lift_log4(c,R):
    """Unique k mod 3^R with 4^k = 1+3*c mod 3^(R+1)."""
    target=1+3*c;k=0;step=1;mod=3
    for _ in range(R):
        mod*=3
        candidates=[k+t*step for t in range(3) if pow(4,k+t*step,mod)==target%mod]
        need(len(candidates)==1,'unique lift');k=candidates[0];step*=3
    return k or step

def convergent_shadow(w,t=0):
    """Construct an odd positive n with prefix w and U^(len(w)+1)(n)=1."""
    need(t>=0,'t');R=len(w);A,B,D=affine(w)
    c=B*pow(D,-1,A)%A if R else 0
    k=lift_log4(c,R)+t*A
    y=((1<<(2*k))-1)//3
    need(y%2==1 and y>0,'terminal odd')
    x=y
    for a in reversed(w):
        z=(x<<a)-1;need(z%3==0,'backward divisibility');x=z//3
        need(x>0 and x%2==1,'positive odd predecessor')
    need(D*y==A*x+B,'affine witness');return x,k,y

def replay_shadow(w,n,k,y):
    x=n
    for a in w:
        x,b=odd_next(x);need(a==b,'forward replay')
    need(x==y and odd_next(x)==(1,2*k),'terminal replay')

def first_hits(B,L):
    """Exact first passage of product 3^k/2^S >= B under geometric laws.
    Prune a prefix only when even all remaining valuations 1 cannot hit.
    """
    need(B>1 and L>0,'threshold');max_s=(3**L//B).bit_length()-1
    active={0:1};hits=collections.Counter()
    for k in range(1,L+1):
        nxt=collections.Counter();p3=3**k
        for s,c in active.items():
            for v in range(s+1,max_s-(L-k)+1):
                if p3>=B<<v: hits[k,v]+=c
                else: nxt[v]+=c
        active=nxt
    h=sum((F(c,1<<s) for (k,s),c in hits.items()),F(0))
    ht=sum((F(c*3**k,1<<(2*s)) for (k,s),c in hits.items()),F(0))
    need(0<=ht<=1 and 2*ht/(3*B)<=h<=ht/B<=F(1,B),'excursion bounds')
    return h,ht

def sample_reserve(rng,N):
    # Floating point is used ONLY for the simulation display, not certificates.
    z=0.;minimum=0.;best=0.;log3=math.log2(3)
    for j in range(1,N+1):
        a=1
        while rng.getrandbits(1)==0:a+=1
        z+=log3-a
        v=z-math.log2(j+1);minimum=min(minimum,v);best=max(best,v-minimum)
    return best/math.log2(N),z/N

def audit(seed):
    rng=random.Random(seed);counts=collections.Counter();examples=[];passages=[]
    for R in range(0,8):
        for w in itertools.product(range(1,5),repeat=R):
            n,k,y=convergent_shadow(w);replay_shadow(w,n,k,y)
            need(1<=k<=3**R,'height of exponent');counts['prefix_certificates']+=1;counts['replayed_valuations']+=R+1
            if R<=4:
                n2,k2,y2=convergent_shadow(w,1);replay_shadow(w,n2,k2,y2)
                need(n2>n and (n2-n)%(2<<sum(w))==0,'infinite family spacing');counts['second_shadow_certificates']+=1
    for R in (8,9,10):
        for _ in range(8):
            w=tuple(rng.randrange(1,10) for _ in range(R));n,k,y=convergent_shadow(w);replay_shadow(w,n,k,y);counts['larger_prefix_certificates']+=1
    for r in (1,2,4,8,16,32,64,128,256,512,1024):
        n=(1<<(r+1))-1;x=n
        for _ in range(r):
            x,a=odd_next(x);need(a==1,'large actual burst')
        need(x==3**r*2-1,'explicit endpoint');counts['all_one_burst_certificates']+=1
    for b in range(1,17):
        B=1<<b;L=8*b;h,ht=first_hits(B,L)
        passages.append(dict(B=B,L=L,scaled_hit_probability=float(B*h),tilted_hit_probability=float(ht),h_num=str(h.numerator),h_den=str(h.denominator)))
        counts['exact_first_passage_certificates']+=1
    # A primitive positive rational cycle is not necessarily an integer cycle.
    # Every finite repetition has a convergent integer shadow, with exact gap.
    for k in range(1,5):
        for w in itertools.product((1,2,3),repeat=k):
            A,B,D=affine(w)
            if D<=A:continue
            z=F(B,D-A);p,q=z.numerator,z.denominator
            for r in (1,2):
                word=w*r;n,h,y=convergent_shadow(word,1);replay_shadow(word,n,h,y)
                gap=q*n-p;need(gap%(2<<sum(word))==0,'cycle shadow congruence')
                if gap:
                    need(abs(gap)>=2<<sum(word),'cycle shadow gap')
                else:
                    need(z==1,'integral shadow closes only at one')
                counts['cycle_shadow_certificates']+=1
    for N in (1024,4096,16384,65536):
        vals=[sample_reserve(rng,N) for _ in range(32)]
        examples.append(dict(N=N,median_reserve_exponent=sorted(x[0] for x in vals)[16],mean_log_drift=sum(x[1] for x in vals)/len(vals)))
        counts['formal_random_paths']+=len(vals);counts['formal_random_operations']+=N*len(vals)
    jobs={
       'shadow_transport_algebra':({'kind':'algebra','variables':['A','B','D','n','y'],'relation':'=','expression':'(- (* 3 (+ (* A n) B)) (+ (* 3 A n) (* 3 B)))'},'PROVED'),
       'dense_basin_not_full_basin':({'kind':'logic','axioms':['(forall ?w (exists ?n (and (Converges ?n) (Realizes ?n ?w))))'],'goal':'(forall ?n (Converges ?n))'},'DISPROVED'),
       'two_case_closure':({'kind':'logic','axioms':['(implies Diverges HasBursts)','(not HasBursts)','(not NontrivialCycle)'],'goal':'(and (not Diverges) (not NontrivialCycle))'},'PROVED')}
    reports={}
    for name,(job,want) in jobs.items():
        report=gi.solve_job(job);need(report['verdict']==want and gi.verify_report(report,job),'GI '+name);reports[name]=report;counts['GI_verified']+=1
        bad=json.loads(json.dumps(report));bad['verdict']='DISPROVED' if want=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});need(not gi.verify_report(bad,job),'GI tamper');counts['GI_tamper_rejections']+=1
    files=(Path(__file__).name,'CornfieldLabs_Ramanujan_Protocol.py','agent_gi_conjecture_generator.py')
    return dict(seed=seed,counts=dict(counts),passages=passages,simulation=examples,GI=reports,source_sha256={f:hashlib.sha256(Path(__file__).with_name(f).read_bytes()).hexdigest() for f in files},proof_status='OPEN: the product-measure burst exponent is not a theorem about positive integer orbits; convergent shadows do not rule out cycles')

def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='cmd',required=True)
    a=sp.add_parser('audit');a.add_argument('--out',type=Path,required=True);a.add_argument('--seed',type=int,default=20261203)
    v=sp.add_parser('verify');v.add_argument('file',type=Path);v.add_argument('--pin',required=True);a=p.parse_args();start=time.perf_counter()
    if a.cmd=='audit':
        need(not a.out.exists(),'no overwrite');r=audit(a.seed);rows,pin=chain([r]);a.out.write_text(json.dumps(dict(rows=rows,pin=pin),indent=2)+'\n')
        bad=json.loads(json.dumps(rows));bad[0]['payload']['counts']['prefix_certificates']+=1
        try:unchain(bad)
        except ValueError:print('Altered ledger rejected')
        else:raise ValueError('altered ledger accepted')
        print(json.dumps(r['counts'],indent=2));print('PASSAGES',json.dumps([{k:v for k,v in d.items() if k not in ('h_num','h_den')} for d in r['passages']]));print('SIMULATION',json.dumps(r['simulation']));print('GI',{k:v['verdict'] for k,v in r['GI'].items()});print('PIN',pin)
    else:
        d=strict(a.file.read_bytes());rows,pin=unchain(d['rows']);need(pin==a.pin==d['pin'] and len(rows)==1,'pin mismatch');need(audit(rows[0]['seed'])==rows[0],'replay mismatch');print('PASS',pin)
    print('elapsed_seconds',time.perf_counter()-start)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Inverse_Basin_Completion.py
FILES['CornfieldLabs_Collatz_Inverse_Basin_Completion.py'] = r'''#!/usr/bin/env python3
"""Inverse Basin Completion. Exact mixed-modulus transport; universal Collatz OPEN."""
import argparse, itertools, json, hashlib, random, time
from pathlib import Path
from CornfieldLabs_Ramanujan_Protocol import chain, unchain, strict
from CornfieldLabs_Collatz_Arithmetic_Burst_Extinction import affine, odd_next, need
import agent_gi_conjecture_generator as gi


def log2_mod3(target, h):
    """Discrete log of a unit modulo 3**h by elementary digit lifting."""
    need(h>=1 and target%3 != 0, 'unit target')
    e=0 if target%3==1 else 1
    period=2; mod=3
    for _ in range(1,h):
        mod*=3
        candidates=[e+j*period for j in range(3) if pow(2,e+j*period,mod)==target%mod]
        need(len(candidates)==1,'unique ternary lift')
        e=candidates[0];period*=3
    return e or period


def bridge(word, z, h=0, r=0, extra=0):
    """x realizes word, x=r mod 3**h, and U**(len(word)+1)(x)=z.
    z must be an odd positive ternary unit. All extra>=0 are legal.
    """
    need(z>0 and z%2==1 and z%3!=0 and h>=0 and extra>=0, 'domain')
    A,B,D=affine(word); m=3**h; M=A*m
    c=((A*r+B)*pow(D,-1,M))%M if M>1 else 0
    modulus=3*M
    e=log2_mod3((1+3*c)*pow(z,-1,modulus)%modulus,len(word)+h+1)
    e+=extra*2*M
    y=((z<<e)-1)//3
    need((z<<e)==3*y+1 and y>0 and y%2==1,'terminal inverse')
    x=(D*y-B)//A
    need(A*x+B==D*y and x>0 and x%2==1 and x%m==r%m,'start identity')
    return x,e,y


def replay(word,z,h,r,x,e,y):
    need(x%3**h==r%3**h,'ternary class')
    v=x
    for a in word:
        v,b=odd_next(v);need(a==b,'word replay')
    need(v==y and odd_next(v)==(z,e),'target replay')


def word_for_residue(r,k):
    """Choose a cylinder contained in an odd residue class mod 2**k."""
    need(k>=1 and r%2==1,'odd residue')
    x=r%(1<<k); word=[]; s=0
    while s<k-1:
        x,a=odd_next(x);word.append(a);s+=a
    return tuple(word)


def audit(seed):
    rng=random.Random(seed); counts={}; examples=[]
    def count(k,n=1):counts[k]=counts.get(k,0)+n
    for h in range(1,9):
        mod=3**h;period=2*3**(h-1)
        for z in range(1,mod,3):
            for target in (z,2*z):
                e=log2_mod3(target,h);need(1<=e<=period and pow(2,e,mod)==target%mod,'log replay');count('discrete_log_checks')
    for R in range(6):
        for word in itertools.product((1,2,3),repeat=R):
            for z in (1,5,7,11,13):
                for h,r in ((0,0),(1,0),(1,1),(1,2),(2,rng.randrange(9))):
                    x,e,y=bridge(word,z,h,r);replay(word,z,h,r,x,e,y)
                    need(e<=2*3**(R+h),'exponent bound');count('mixed_word_bridges');count('forward_replay_operations',R+1)
                    if R<=2:
                        xx,ee,yy=bridge(word,z,h,r,1);replay(word,z,h,r,xx,ee,yy)
                        need(xx>x and (xx-x)%(3**h*(2<<sum(word)))==0,'infinite family');count('second_representatives')
    # Simultaneous binary and ternary residue requirements; target arbitrary.
    for k in range(1,7):
        for r in range(1,1<<k,2):
            w=word_for_residue(r,k)
            for h in range(3):
                for t in range(3**h):
                    z=rng.choice((1,5,7,11,13,17,19,23,25,29))
                    x,e,y=bridge(w,z,h,t);replay(w,z,h,t,x,e,y)
                    need(x%(1<<k)==r,'binary class');count('mixed_residue_bridges')
    # Uniform injection of targets into a fixed cylinder, exact height bound.
    for w in ((1,),(1,2),(2,3,1),(1,1,1,1)):
        A,B,D=affine(w); h=1; M=A*3**h; seen=set()
        for z in range(1,1000,2):
            if z%3==0:continue
            x,e,y=bridge(w,z,h,2);replay(w,z,h,2,x,e,y)
            need(x not in seen and 3*A*x<D*(z<<(2*M)), 'injectivity or size');seen.add(x);count('injective_height_certificates')
    for z in (1,5,7,11):
        w=(1,1,1);x,e,y=bridge(w,z,1,2);replay(w,z,1,2,x,e,y)
        examples.append(dict(target=z,start=str(x),terminal=str(y),exponent=e,word=list(w),ternary_residue=2))
    jobs={
      'affine_bridge_algebra':({'kind':'algebra','variables':['A','B','D','x','y'],'relation':'=','expression':'(- (* 3 (- (* D y) B)) (- (* 3 D y) (* 3 B)))'},'PROVED'),
      'density_not_equality':({'kind':'logic','axioms':['(forall ?r (exists ?x (and (Basin ?x) (Class ?x ?r))))'],'goal':'(forall ?x (Basin ?x))'},'DISPROVED'),
      'conditional_count_gap':({'kind':'logic','axioms':['(implies Counterexample LargeComplement)','(not LargeComplement)'],'goal':'(not Counterexample)'},'PROVED')}
    reports={}
    for name,(job,want) in jobs.items():
        rep=gi.solve_job(job);need(rep['verdict']==want and gi.verify_report(rep,job),'GI '+name);reports[name]=rep;count('GI_verified')
        bad=json.loads(json.dumps(rep));bad['verdict']='DISPROVED' if want=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});need(not gi.verify_report(bad,job),'GI tamper');count('GI_tamper_rejected')
    files=(Path(__file__).name,'CornfieldLabs_Ramanujan_Protocol.py','CornfieldLabs_Collatz_Arithmetic_Burst_Extinction.py','agent_gi_conjecture_generator.py')
    return dict(seed=seed,counts=counts,examples=examples,GI=reports,source_sha256={f:hashlib.sha256(Path(__file__).with_name(f).read_bytes()).hexdigest() for f in files},proof_status='OPEN: no independent upper bound below inverse-basin lower exponent; residue saturation is not equality')


def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='cmd',required=True)
    a=sp.add_parser('audit');a.add_argument('--out',type=Path,required=True);a.add_argument('--seed',type=int,default=20261203)
    v=sp.add_parser('verify');v.add_argument('file',type=Path);v.add_argument('--pin',required=True);args=p.parse_args();start=time.perf_counter()
    if args.cmd=='audit':
        need(not args.out.exists(),'no overwrite');r=audit(args.seed);rows,pin=chain([r]);args.out.write_text(json.dumps(dict(rows=rows,pin=pin),indent=2)+'\n')
        bad=json.loads(json.dumps(rows));bad[0]['payload']['counts']['mixed_word_bridges']+=1
        try:unchain(bad)
        except ValueError:print('Altered ledger rejected')
        else:raise ValueError('altered ledger accepted')
        print(json.dumps(r['counts'],indent=2));print('EXAMPLES',json.dumps(r['examples']));print('GI',{k:v['verdict'] for k,v in r['GI'].items()});print('PIN',pin)
    else:
        d=strict(args.file.read_bytes());rows,pin=unchain(d['rows']);need(pin==args.pin==d['pin'] and len(rows)==1,'pin mismatch');need(audit(rows[0]['seed'])==rows[0],'replay mismatch');print('PASS',pin)
    print('elapsed_seconds',time.perf_counter()-start)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Population_Collapse.py
FILES['CornfieldLabs_Collatz_Population_Collapse.py'] = r'''#!/usr/bin/env python3
"""Population Collapse: exact finite audits, not a universal Collatz proof."""
import argparse, bisect, itertools, json, math, time, hashlib
from pathlib import Path
from CornfieldLabs_Collatz_Inverse_Basin_Completion import bridge, word_for_residue, replay
import agent_gi_conjecture_generator as gi

def T(n):
    return (3*n+1)//2 if n&1 else n//2

def unit_target(n):
    b=(n&-n).bit_length()-1
    m=n>>b
    if m%3: return m,b,0
    v=3*m+1; a=(v&-v).bit_length()-1
    return v>>a,b,a

def require(p):
    if not p: raise ValueError('certificate failure')

def threshold(k):
    # Smallest o with 3**(o+1) > 2**k, by integer comparison.
    o=0
    while 3**(o+1)<=2**k: o+=1
    return o

def survivor_count(k):
    return sum(math.comb(k,o) for o in range(threshold(k),k+1))

def audit():
    counts={}; shells=[]
    for n in range(1,100001):
        z,b,a=unit_target(n)
        require(z>0 and z%2 and z%3)
        if a: require(3*(n>>b)+1==z<<a and 6*n>=z<<(a+b))
        else: require(n==z<<b)
    counts['unit_factorizations']=100000
    # Independent finite test of the geometric counting majorant, for artificial
    # subsets of unit targets (not alleged Collatz counterexamples).
    checks=0
    for mod in (5,7,11,17):
        for r in range(mod):
            X=4096
            units=[z for z in range(1,6*X+1,2) if z%3 and z%mod==r]
            for Y in (64,256,1024,4096):
                actual=sum(unit_target(n)[0]%mod==r for n in range(1,Y+1))
                upper=sum((j+1)*bisect.bisect_right(units,(6*Y)>>j) for j in range((6*Y).bit_length()))
                require(actual<=upper);checks+=1
    counts['artificial_population_majorants']=checks
    checks=0
    for k in range(1,5):
        for r in range(1,1<<k,2):
            w=word_for_residue(r,k); S=sum(w); A=3**len(w)
            for h in (0,1):
                for t in range(3**h):
                    seen=set(); M=A*3**h
                    for z in range(1,100,2):
                        if z%3==0:continue
                        x,e,y=bridge(w,z,h,t);replay(w,z,h,t,x,e,y)
                        require(x%(1<<k)==r and x not in seen and 3*A*x < (z<< (S+2*M)))
                        seen.add(x);checks+=1
    counts['local_injection_checks']=checks
    for k in (8,10,12,14,16,18,20):
        count=0; bound=survivor_count(k)
        for n in range(1<<k,1<<(k+1)):
            x=n
            for j in range(k):
                x=T(x)
                if x<n:break
            else: count+=1
        require(count<=bound)
        shells.append({'k':k,'starts':1<<k,'no_descent_within_k':count,'binomial_upper':bound,'threshold':threshold(k)})
    counts['finite_shell_starts']=sum(s['starts'] for s in shells)
    # Directly verify parity words form a bijection for selected k.
    checks=0
    for k in range(1,13):
        seen=set()
        for n in range(1,1+(1<<k)):
            x=n; w=0
            for j in range(k):
                w|=(x&1)<<j;x=T(x)
            seen.add(w);checks+=1
        require(len(seen)==1<<k)
    counts['parity_word_checks']=checks
    jobs={
      'critical_mass_conditional':({'kind':'logic','axioms':['(implies Counterexample InfiniteCriticalMass)','(not InfiniteCriticalMass)'],'goal':'(not Counterexample)'},'PROVED'),
      'bad_need_not_be_record_minimum':({'kind':'logic','axioms':['(forall ?x (implies (RecordBad ?x) (Bad ?x)))'],'goal':'(forall ?x (implies (Bad ?x) (RecordBad ?x)))'},'DISPROVED')}
    reports={}
    for name,(job,want) in jobs.items():
        rep=gi.solve_job(job);require(rep['verdict']==want and gi.verify_report(rep,job));reports[name]=rep
    counts['GI_reports_verified']=len(reports)
    p=math.log(2,3); entropy=-p*math.log2(p)-(1-p)*math.log2(1-p)
    return {'status':'OPEN','counts':counts,'shells':shells,'entropy_exponent':entropy,'GI':reports,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--out',type=Path);p.add_argument('--verify',type=Path);a=p.parse_args();t=time.perf_counter();r=audit()
    if a.verify:require(json.loads(a.verify.read_text())==r);print('DETERMINISTIC REPLAY PASS')
    if a.out:
        if a.out.exists():raise FileExistsError(a.out)
        a.out.write_text(json.dumps(r,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:v for k,v in r.items() if k!='GI'},indent=2));print('GI', {k:v['verdict'] for k,v in r['GI'].items()});print('seconds',time.perf_counter()-t)
'''

# ========================================================================
# CornfieldLabs_Collatz_Final_Harvest.py
FILES['CornfieldLabs_Collatz_Final_Harvest.py'] = r'''#!/usr/bin/env python3
"""CornfieldLabs Collatz Omega XX — The Final Harvest.
Exact finite shell certificates, critical-mass target, and scope checks.
No finite test or conditional certificate is promoted to a universal proof.
"""
import argparse
from array import array
from fractions import Fraction
from pathlib import Path
from collections import Counter
import hashlib
import json
import math
import time
import agent_gi_conjecture_generator as gi

ROOT = Path(__file__).resolve().parent
S = Fraction(21, 25)

def require(condition):
    if not condition:
        raise ValueError('certificate failed')

def T(n):
    return (3*n+1)//2 if n & 1 else n//2

def stopping_times(limit, cap=4096):
    """Exact memoized first hitting times of 1 for n < limit.
    The cap is operational, not mathematical: exceeding it aborts the audit.
    """
    times = array('i', [-1])*limit
    times[1] = 0
    transitions = 0
    for n in range(2, limit):
        if times[n] >= 0:
            continue
        path = []
        x = n
        while x >= limit or times[x] < 0:
            if len(path) >= cap:
                raise RuntimeError(f'UNRESOLVED start {n}; cap {cap}')
            path.append(x)
            x = T(x)
        transitions += len(path)
        t = times[x]
        for x in reversed(path):
            t += 1
            if x < limit:
                if times[x] >= 0:
                    require(times[x] == t)
                times[x] = t
    return times, transitions

def lower_binomial(j, h):
    """At least these shell starts cannot hit 1 within j+h shortcut steps.
    For h>=1, 3**o > 2**h excludes all starts with o odd prefix steps.
    """
    require(j >= 1 and h >= 1)
    o = 0
    while o <= j and 3**o <= 2**h:
        o += 1
    return sum(math.comb(j, r) for r in range(o, j+1))

def entropy(p):
    return -p*math.log2(p)-(1-p)*math.log2(1-p)

def critical_time():
    lo, hi = .5, 1-1e-15
    for _ in range(80):
        p=(lo+hi)/2
        if entropy(p)>float(S): lo=p
        else: hi=p
    p=(lo+hi)/2
    return {'p':p,'linear_coefficient':1+p*math.log2(3),
            'log2_correction_coefficient':math.log2(3)/(2*math.log2(p/(1-p)))}

def inverse_layers(target, depth):
    """Distinct reverse shortcut iterates of target > 2 with no cycle observed.
    Only used for the known convergent target 5, never a putative counterexample.
    """
    require(target == 5)
    seen = {target}; level = {target}; rows = []
    for j in range(depth+1):
        rows.append({'depth':j,'count':len(level), 'cumulative_count':len(seen),
                     'weight_lower_dyadic':str(sum((Fraction(1,1 << ((21*x.bit_length()+24)//25)) for x in level),Fraction(0)))})
        if j==depth: break
        nxt=set()
        for y in level:
            nxt.add(2*y)
            if y%3==2:
                x=(2*y-1)//3
                require(x>0 and x&1 and T(x)==y)
                nxt.add(x)
        require(not (nxt & seen))
        seen.update(nxt); level=nxt
    return rows

def manifest():
    files=sorted(ROOT.glob('CornfieldLabs_Collatz_*.py'))
    return {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in files}

def audit(max_shell=19):
    require(3<=max_shell<=23)
    times, transitions=stopping_times(1<<(max_shell+1))
    counts={'starting_integers':len(times)-1,'memoized_shortcut_operations':transitions}
    shell_rows=[]; independent=0; parity_checks=0
    # Shortcut-time budgets are rational multiples of shell bit index j.
    schedules={'17/8':(17,8),'3':(3,1),'4':(4,1),'8':(8,1),'16':(16,1),'32':(32,1)}
    partial={name:Fraction(0) for name in schedules}
    for j in range(1,max_shell+1):
        lo,hi=1<<j,1<<(j+1)
        hist=Counter(times[lo:hi])
        require(sum(hist.values())==hi-lo and min(hist)>=0)
        survivors={}; theoretical={}
        for name,(a,b) in schedules.items():
            k=a*j//b
            count=sum(v for t,v in hist.items() if t>k)
            lower=lower_binomial(j,k-j)
            require(count>=lower)
            survivors[name]=count;theoretical[name]=lower
            # exact rational overestimate for finite shell contribution
            partial[name]+=Fraction(count,1 << ((21*j)//25))
        if j<=min(14,max_shell):
            seen=set(); odd_hist=Counter()
            for n in range(lo,hi):
                x=n; w=0; o=0
                for i in range(j):
                    b=x&1; w|=b<<i; o+=b; x=T(x)
                require(x*(1<<j)>=n*3**o)
                seen.add(w); odd_hist[o]+=1; parity_checks+=1
                x=n; t=0
                while x!=1:
                    x=T(x);t+=1
                    require(t<=4096)
                require(t==times[n]);independent+=1
            require(len(seen)==1<<j)
            require(all(odd_hist[o]==math.comb(j,o) for o in range(j+1)))
        shell_rows.append({'j':j,'starts':hi-lo,'maximum_shortcut_stopping_time':max(hist),
                           'survivors':survivors,'unconditional_survivor_lower':theoretical})
    counts['independent_stopping_time_replays']=independent
    counts['independent_parity_words']=parity_checks
    # An inverse tree for a certified convergent target, not for an alleged bad orbit.
    layers=inverse_layers(5,28)
    counts['distinct_reverse_states_of_5']=layers[-1]['cumulative_count']
    # Native logical proofs and countermodels: the analytic lemmas are proved in README.
    jobs={
      'critical_mass_closure':({'kind':'logic','axioms':['(implies Counterexample InfiniteCriticalMass)','(not InfiniteCriticalMass)'],'goal':'(not Counterexample)'},'PROVED'),
      'finite_shells_do_not_certify_tail':({'kind':'logic','axioms':['FiniteShellsCertified'],'goal':'InfiniteTailSummable'},'DISPROVED'),
      'local_inverse_contraction_obstruction':({'kind':'logic','axioms':['(implies LocalContraction FiniteAncestorMass)','(not FiniteAncestorMass)'],'goal':'(not LocalContraction)'},'PROVED'),
      'counterexample_population_conditional':({'kind':'logic','axioms':['(implies Counterexample InfiniteCriticalMass)','(implies SummableShellCover (not InfiniteCriticalMass))','SummableShellCover'],'goal':'(not Counterexample)'},'PROVED'),
    }
    reports={}
    for name,(job,want) in jobs.items():
        rep=gi.solve_job(job)
        require(rep['verdict']==want and gi.verify_report(rep,job))
        reports[name]=rep
    counts['native_GI_reports']=len(reports)
    return {'status':'OPEN','proof_obligation':'independent summable infinite shell upper bound',
            'verified_starting_range':[1,len(times)-1], 'counts':counts,
            'shells':shell_rows,'finite_partial_mass_upper_dyadic':{k:str(v) for k,v in partial.items()},
            'necessary_time_budget_asymptotic':critical_time(),'inverse_target_5_layers':layers,
            'GI':reports,'source_manifest':manifest(),
            'agent_gi_sha256':hashlib.sha256(Path(gi.__file__).read_bytes()).hexdigest()}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--max-shell',type=int,default=22)
    p.add_argument('--out',type=Path)
    p.add_argument('--verify',type=Path)
    a=p.parse_args();start=time.perf_counter()
    r=audit(a.max_shell)
    if a.verify:
        require(json.loads(a.verify.read_text())==r)
        print('DETERMINISTIC REPLAY PASS')
    if a.out:
        if a.out.exists():raise FileExistsError(a.out)
        a.out.write_text(json.dumps(r,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:r[k] for k in ('status','verified_starting_range','counts','necessary_time_budget_asymptotic','finite_partial_mass_upper_dyadic')},indent=2))
    print('j, starts, max_time, survivors at 17j/8, 4j, 8j, 16j, 32j')
    for row in r['shells']:
        print(row['j'],row['starts'],row['maximum_shortcut_stopping_time'],*(row['survivors'][k] for k in ('17/8','4','8','16','32')))
    print('GI', {k:v['verdict'] for k,v in r['GI'].items()})
    print('archived architectures',len(r['source_manifest']))
    print('seconds',time.perf_counter()-start)

if __name__=='__main__': main()
'''

# ========================================================================
# CornfieldLabs_Collatz_Critical_Mass_Extinction.py
FILES['CornfieldLabs_Collatz_Critical_Mass_Extinction.py'] = r'''#!/usr/bin/env python3
"""Critical Mass Extinction: exact early-excursion upper bound and sieve obstruction.
Universal survivor summability is OPEN. No finite test is a universal proof.
"""
import argparse, json, math, time, hashlib
from pathlib import Path
from fractions import Fraction
import agent_gi_conjecture_generator as gi
from CornfieldLabs_Collatz_Final_Harvest import T, stopping_times, require

def audit(max_shell):
    require(1<=max_shell<=22)
    times, transitions=stopping_times(1<<(max_shell+1))
    rows=[]; ops=0; replay=0
    for j in range(1,max_shell+1):
        base=1<<j; b=(j+4)//5; threshold=3*(base<<b)
        rare=0; barrier=0; none_below=0; seen=set(); count_r=0
        r=0
        while 3**r<base:r+=1
        tails={str(c):[0,0] for c in (8,16,32)}
        for n in range(base,2*base):
            x=n; a=1; high=False; record=True; coef_record=True; word=0; odd=0
            for t in range(1,j+1):
                bit=x&1; odd+=bit; word|=bit<<(t-1); a*=3 if bit else 1
                x=T(x); ops+=1
                # x <= (n+(2^t-1)/3)*a/2^t, all exact.
                require(3*(x<<t)<=a*(3*n+(1<<t)-1))
                if x>=threshold:
                    high=True
                    require(a>=1<<(t+b))
                if x<n:record=False
                if a<(1<<t):coef_record=False
            if j<=14:
                require(word not in seen); seen.add(word); replay+=1
            if high:rare+=1
            if record:none_below+=1
            if coef_record and odd==r:count_r+=1
            if coef_record:require(record); barrier+=1
            for c in (8,16,32):
                if times[n]>c*j:tails[str(c)][int(not high)]+=1
        require(rare<=base>>b)
        require(count_r*j>=math.comb(j,r))
        require(none_below>=barrier>=count_r)
        rows.append(dict(j=j,starts=base,early_peak_threshold=threshold,rare=rare,rare_upper=base>>b,
            no_descent=none_below,coefficient_survivors=barrier,critical_odd_count=r,
            critical_word_survivors=count_r,rotation_lower=(math.comb(j,r)+j-1)//j,
            hitting_time_survivors_high_and_low_peak=tails))
    jobs={
       'split_mass_closure':({'kind':'logic','axioms':['(implies (and HighMassFinite LowMassFinite) TotalMassFinite)','(implies Counterexample (not TotalMassFinite))','HighMassFinite','LowMassFinite'],'goal':'(not Counterexample)'},'PROVED'),
       'high_mass_alone_not_enough':({'kind':'logic','axioms':['HighMassFinite','(implies Counterexample (not TotalMassFinite))'],'goal':'(not Counterexample)'},'DISPROVED'),
       'non_descent_not_all_survivors':({'kind':'logic','axioms':['(implies NoDescent Survivor)'],'goal':'(implies Survivor NoDescent)'},'DISPROVED')}
    reports={}
    for name,(job,want) in jobs.items():
        rep=gi.solve_job(job);require(rep['verdict']==want and gi.verify_report(rep,job));reports[name]=rep
    return {'status':'OPEN','scope':'early high excursions only; low-excursion infinite survivor mass unproved',
      'range':[1,len(times)-1], 'counts':{'starts':len(times)-1,'memoized_operations':transitions,'prefix_operations':ops,'parity_bijection_checks':replay},
      'early_peak_weighted_mass_upper':50,'shells':rows,'GI':reports,
      'agent_gi_sha256':hashlib.sha256(Path(gi.__file__).read_bytes()).hexdigest()}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--max-shell',type=int,default=19);p.add_argument('--out',type=Path);p.add_argument('--verify',type=Path);a=p.parse_args();t=time.perf_counter();res=audit(a.max_shell)
    if a.verify:require(json.loads(a.verify.read_text())==res);print('DETERMINISTIC REPLAY PASS')
    if a.out:
        with a.out.open('x') as f:json.dump(res,f,indent=2,sort_keys=True);f.write('\n')
    print(res['status'],res['counts']);print('j starts high_peak high_upper no_descent critical_rotation_lower 16j_high_low')
    for row in res['shells']:print(*(row[k] for k in ('j','starts','rare','rare_upper','no_descent','rotation_lower')),row['hitting_time_survivors_high_and_low_peak']['16'])
    print('GI', {k:v['verdict'] for k,v in res['GI'].items()});print('seconds',time.perf_counter()-t)
if __name__=='__main__':main()
'''

# ========================================================================
# CornfieldLabs_Ramanujan_Protocol.py
FILES['CornfieldLabs_Ramanujan_Protocol.py'] = r'''#!/usr/bin/env python3
"""CornfieldLabs Ramanujan Protocol | Conjecture. Challenge. Repair. Verify. Preserve.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Uses installed local CornfieldLabs modules; no network and no private data.
Run: python CornfieldLabs_Ramanujan_Protocol.py run --out ramanujan_run
Replay: python CornfieldLabs_Ramanujan_Protocol.py verify ramanujan_run --pin DIGEST
Finite challenges are not universal proofs. This is not a security sandbox.
"""
import argparse, collections, copy, hashlib, importlib, itertools, json, math
import os, pathlib, random, sys, tempfile, time, shutil
from pathlib import Path

VERSION = 'ramanujan-protocol-v1'
FOLDERS = ('proofbridge_addon','hardy_addon','hardy_stream','hardy_forge','classics_x',
           'cage_match','cage_match_x','orchestra_addon','cultivator_addon','discovery',
           'genesis_interrogation','evidence_freezer')
RULES = ('rename','gauge','duplicate','tautology','sign_noise')
CLAIMS = {r: 'SAT verdict invariant under '+r for r in RULES}
CLAIMS['sign_noise'] = 'Unsigned incidence alone determines satisfiability'

def require(ok, reason):
    if not ok: raise ValueError(reason)

def canonical(x):
    return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()

def sha(x): return hashlib.sha256(x).hexdigest()
def hash_obj(x): return sha(canonical(x))
def write(p,x): Path(p).write_bytes(canonical(x))
def strict(raw):
    def pairs(items):
        d={}
        for k,v in items:
            require(k not in d,'duplicate JSON key');d[k]=v
        return d
    def bad(v): raise ValueError('nonfinite JSON')
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=bad)

def load(root):
    root=Path(root).resolve()
    for p in [root,*(root/f for f in FOLDERS)]:
        if p.is_dir():sys.path.append(str(p))
    # The Genesis reference worker is a fresh Python subprocess.
    os.environ['PYTHONPATH']=os.pathsep.join([str(root),*(str(root/f) for f in FOLDERS if (root/f).is_dir()),os.environ.get('PYTHONPATH','')])
    names=dict(core='CornfieldLabs',pb='CornfieldLabs_ProofBridge',cx='CornfieldLabs_Classics_X',
        hardy='CornfieldLabs_Hardy',guard='CornfieldLabs_Hardy_Guard',
        arena='CornfieldLabs_CageMatch_X',genesis='CornfieldLabs_Genesis_Interrogation',
        twins='CornfieldLabs_SpectralTwins',freezer='CornfieldLabs_Evidence_Freezer')
    return {k:importlib.import_module(v) for k,v in names.items()}

def cnf_file(p,cs,n):
    Path(p).write_text(f'p cnf {n} {len(cs)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cs),encoding='ascii')

def bound(M,cs,n,ev):
    # Same normalized input binding as ProofBridge, using its published envelope.
    return dict(version='proofbridge-1.0.0',problem_sha256=M['hardy'].problem_digest(cs,n),verdict=ev['verdict'],evidence=ev)

def checked(M,cs,n,record):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'input.cnf';q=Path(d)/'proof.json'
        cnf_file(p,cs,n);write(q,record)
        return M['guard'].verify_file(p,q)

def solve(M,cs,n):
    # Structural routes first. Reference completion has its own timeout.
    r=M['pb'].solve(cs,n,fallback=False);route='ProofBridge'
    if r['verdict']=='UNKNOWN':
        r,_=M['cx'].solve(cs,n);route='Classics X'
    if r['verdict']=='UNKNOWN':
        r=M['genesis'].projected_solve(cs,n,timeout=None if n<=12 else 5);route=r['route']
        if r['verdict']!='UNKNOWN':r=bound(M,cs,n,r['evidence'])
    if r['verdict']=='UNKNOWN':return dict(verdict='UNKNOWN',route=route,reason='bounded portfolio unresolved')
    ev={k:r[k] for k in ('version','problem_sha256','verdict','evidence')}
    result=checked(M,cs,n,ev)
    require(result.get('verified') is True and result.get('verdict')==ev['verdict'],str(result))
    return dict(verdict=ev['verdict'],route=route,certificate=ev)

def brute(cs,n):
    require(n<=12,'oracle size limit')
    return 'SAT' if any(all(any(x[abs(l)-1]==int(l>0) for l in c) for c in cs) for x in itertools.product((0,1),repeat=n)) else 'UNSAT'

def random_cases(seed,count):
    rng=random.Random(seed)
    for i in range(count):
        n=6+i%3;m=round(n*(3.8,4.26,4.7)[i%3])
        cs=[[v*rng.choice((-1,1)) for v in rng.sample(range(1,n+1),3)] for _ in range(m)]
        yield cs,n

def transform(cs,n,rule,seed):
    rng=random.Random(seed);out=copy.deepcopy(cs)
    if rule=='rename':
        p=list(range(1,n+1));rng.shuffle(p);out=[[(1 if l>0 else -1)*p[abs(l)-1] for l in c] for c in out];rng.shuffle(out)
    elif rule=='gauge':
        signs=[rng.choice((-1,1)) for _ in range(n)];out=[[l*signs[abs(l)-1] for l in c] for c in out]
    elif rule=='duplicate':out+=copy.deepcopy(out[::2])
    elif rule=='tautology':out+=[[1,-1]]
    elif rule=='sign_noise':out=[[abs(l)*rng.choice((-1,1)) for l in c] for c in out]
    else:raise ValueError('unknown transformation')
    return out

def row(M,cs,n,**meta):
    result=solve(M,cs,n)
    if n<=12:require(result['verdict'] in ('UNKNOWN',brute(cs,n)),'oracle disagreement')
    return dict(n=n,cs=cs,**meta,**result)

def moment_repair(M,record):
    require(M['twins'].verify(record),'Spectral Twins failed replay')
    a,b=[record['witnesses'][k] for k in ('SAT','UNSAT')]
    require(len(a['cs'])==len(b['cs']),'different clause count')
    m=len(a['cs']);moments=[];counts=[];histograms=[]
    for w in (a,b):
        v=M['twins'].energies(w['cs'],w['n']);hist=collections.Counter(v)
        # binomial moments: sum_x C(V(x),j); exact integer arithmetic.
        z=[sum(c*math.comb(k,j) for k,c in hist.items() if k>=j) for j in range(m+1)]
        count=sum((-1)**j*q for j,q in enumerate(z));require(count==hist[0],'moment inversion failed')
        counts.append(count);moments.append(z);histograms.append(dict(sorted(hist.items())))
    first=next(j for j,(x,y) in enumerate(zip(*moments)) if x!=y)
    return dict(first_separating_binomial_moment=first,clause_count=m,zero_counts=counts,
                binomial_moments=moments,energy_histograms=[{str(k):v for k,v in h.items()} for h in histograms],
                theorem='For V integer in [0,m], sum_j (-1)^j C(V,j) = 1[V=0].',
                scope='Exact identity; computing moments can be exponential. No complexity claim.')

def chain(rows):
    prev='0'*64;out=[]
    for i,r in enumerate(rows):
        body=dict(index=i,previous=prev,payload=r);prev=hash_obj(body);out.append(dict(**body,sha256=prev))
    return out,prev

def unchain(rows):
    payload=[];prev='0'*64
    for i,r in enumerate(rows):
        require(set(r)=={'index','previous','payload','sha256'} and r['index']==i and r['previous']==prev,'ledger link mismatch')
        require(r['sha256']==hash_obj({k:r[k] for k in ('index','previous','payload')}),'ledger hash mismatch')
        prev=r['sha256'];payload.append(r['payload'])
    return payload,prev

def outcomes(rows):
    bases={};stats={r:collections.Counter() for r in RULES};first={}
    for x in rows:
        if x['kind']=='base':bases[x['id']]=x
        if x['kind']=='challenge':
            b=bases[x['base']];r=x['rule'];phase=x['phase'];v=x['verdict'];w=b['verdict']
            status='UNRESOLVED' if 'UNKNOWN' in (v,w) else ('AGREES' if v==w else 'REFUTED')
            stats[r][phase+'_'+status]+=1
            if status=='REFUTED':first.setdefault(r,[b['id'],x['id']])
    return dict(claims={r:dict(claim=CLAIMS[r],status='REFUTED' if r in first else 'NOT_REFUTED_IN_TESTS',counts=dict(stats[r]),witness=first.get(r)) for r in RULES},
                verdicts=dict(collections.Counter(x['verdict'] for x in rows)),routes=dict(collections.Counter(x['route'] for x in rows)))

def replay_rows(M,rows):
    seen={};gi=0;checks=0;moment_checks=0
    for x in rows:
        require(x['id'] not in seen,'duplicate case ID');cs=x['cs'];n=x['n'];v=x['verdict']
        if x['kind']=='challenge':
            b=seen[x['base']];require(b['kind']=='base' and b['n']==n and b['phase']==x['phase'],'bad base link')
            require(cs==transform(b['cs'],n,x['rule'],x['transform_seed']),'challenge transformation mismatch')
        if v!='UNKNOWN':
            q=checked(M,cs,n,x['certificate']);require(q.get('verified') is True and q.get('verdict')==v,'certificate rejection: '+x['id']);checks+=1
        else:require('certificate' not in x,'UNKNOWN carries evidence')
        if n<=12:
            require(v in ('UNKNOWN',brute(cs,n)),'oracle mismatch')
            hist=collections.Counter(M['twins'].energies(cs,n))
            z=[sum(c*math.comb(k,j) for k,c in hist.items() if k>=j) for j in range(len(cs)+1)]
            require(sum((-1)**j*q for j,q in enumerate(z))==hist[0],'moment identity mismatch');moment_checks+=1
        if 'gi' in x:
            report=x['gi'];job=dict(kind='sat',n=n,clauses=M['core']._validated(cs,n),budget=100000)
            require(M['core'].engine('agent-gi11').verify_report(report,job) and report['verdict']==v,'GI replay mismatch');gi+=1
        seen[x['id']]=x
    return dict(portable_replays=checks,gi_replays=gi,small_oracle_checks=sum(x['n']<=12 for x in rows),moment_identity_checks=moment_checks)

def forge(M,rows):
    valid=[x for x in rows if x['verdict']!='UNKNOWN'];sat=next(x for x in valid if x['verdict']=='SAT');unsat=next(x for x in valid if x['verdict']=='UNSAT')
    n=0
    for x in valid:
        bad=copy.deepcopy(x['certificate']);bad['problem_sha256']='0'*64
        require(not checked(M,x['cs'],x['n'],bad)['verified'],'forged hash accepted');n+=1
        bad=copy.deepcopy(x['certificate']);bad['verdict']='SAT' if x['verdict']=='UNSAT' else 'UNSAT'
        require(not checked(M,x['cs'],x['n'],bad)['verified'],'conflicting verdict accepted');n+=1
    # A contradiction certificate rebound to a satisfiable input, not just a bad hash.
    bad=copy.deepcopy(unsat['certificate']);bad['problem_sha256']=M['hardy'].problem_digest(sat['cs'],sat['n'])
    require(not checked(M,sat['cs'],sat['n'],bad)['verified'],'cross-instance mathematical forgery accepted');n+=1
    # Change a model to a wrong-sized one, preserving the correct input hash.
    bad=copy.deepcopy(sat['certificate']);bad['evidence']['model']=[]
    require(not checked(M,sat['cs'],sat['n'],bad)['verified'],'bad model accepted');n+=1
    ledger,_=chain(rows);bad=copy.deepcopy(ledger);bad[0]['payload']['route']='altered'
    try:unchain(bad)
    except ValueError:n+=1
    else:raise ValueError('broken ledger accepted')
    return n

def locate(root,*parts):
    p=Path(root).joinpath(*parts)
    return p if p.is_file() else Path(root)/parts[-1]

def verify(M,out,pin):
    out=Path(out);manifest=strict((out/'manifest.json').read_bytes());require(hash_obj(manifest)==pin,'manifest pin mismatch')
    for f,d in manifest['files'].items():
        parts=f.split('/');require((len(parts)==1 or len(parts)==2 and parts[0]=='sources') and all(x not in ('','.','..') and '\\' not in x and ':' not in x for x in parts) and f not in ('manifest.json','PIN.txt'),'unsafe manifest name')
        path=out/f;require(path.is_file() and not path.is_symlink() and not (out/'sources').is_symlink(),'unsafe payload');require(sha(path.read_bytes())==d,'payload changed: '+f)
    rows,end=unchain(strict((out/'ledger.json').read_bytes()));require(end==manifest['ledger_tip'],'wrong ledger tip')
    plan=strict((out/'plan.json').read_bytes());require(hash_obj(plan)==manifest['plan_sha256'] and plan['claims']==CLAIMS,'plan mismatch')
    by_id={x['id']:x for x in rows}
    for phase,s in [('train',plan['seed']),('holdout',plan['holdout_seed'])]:
        for i,(cs,n) in enumerate(random_cases(s,plan['count_per_split'])):
            ident=f'{phase}-{i:03d}';b=by_id[ident];require(b['cs']==cs and b['n']==n and b['phase']==phase and b['kind']=='base','planned base missing or altered')
            for j,r in enumerate(RULES):
                x=by_id[ident+'-'+r];require(x['base']==ident and x['rule']==r and x['transform_seed']==s+1009*i+j,'planned challenge altered')
    require(sum(x['kind'] in ('base','challenge') for x in rows)==12*plan['count_per_split'],'split size mismatch')
    report=replay_rows(M,rows);summary=strict((out/'summary.json').read_bytes());require(summary['outcomes']==outcomes(rows) and summary['replay']==report,'summary mismatch')
    if 'spectral_twins.json' in manifest['files']:
        repair=moment_repair(M,strict((out/'spectral_twins.json').read_bytes()));require(repair==summary['moment_repair'],'moment repair mismatch')
    return dict(verified=True,manifest_sha256=pin,**report)

def run(M,root,out,seed,count):
    out=Path(out);out.mkdir(parents=True,exist_ok=False);t=time.perf_counter();rows=[]
    # Freeze the questions and split before observing outcomes.
    plan=dict(version=VERSION,seed=seed,count_per_split=count,holdout_seed=seed+104729,claims=CLAIMS,policy='ProofBridge -> Classics X -> bounded Genesis projection + reference CDCL')
    write(out/'plan.json',plan)
    for phase,s in [('train',seed),('holdout',seed+104729)]:
        for i,(cs,n) in enumerate(random_cases(s,count)):
            ident=f'{phase}-{i:03d}';b=row(M,cs,n,id=ident,kind='base',phase=phase)
            if i<8 and b['verdict']!='UNKNOWN':b['gi']=M['core'].gi_check(cs,n,100000)
            rows.append(b)
            for j,r in enumerate(RULES):
                ts=s+1009*i+j;new=transform(cs,n,r,ts)
                rows.append(row(M,new,n,id=ident+'-'+r,kind='challenge',phase=phase,base=ident,rule=r,transform_seed=ts))
    # Separate structured challenges with portable certificates, not just random CNF.
    cases=[('hall-unsat',M['pb'].pigeonhole(7,6)),('hall-sat',M['pb'].pigeonhole(6,6)),
           ('xor-unsat',M['pb'].parity_cycle(9,True)),('xor-sat',M['pb'].parity_cycle(9,False)),
           ('wide-xor',M['cx'].graph_formula(25,M['cx'].grid(5))),('wide-xor-control',M['cx'].graph_formula(25,M['cx'].grid(5),odd=False))]
    for name,(cs,n) in cases:rows.append(row(M,cs,n,id=name,kind='structured',phase='external'))
    f=locate(root,'genesis_interrogation','GENESIS_FRONTIER_70.cnf')
    if f.is_file():
        cs,n=M['hardy'].read_cnf(f);rows.append(row(M,cs,n,id='archived-frontier',kind='historical',phase='external'))
    repair=None;f=locate(root,'discovery','spectral_twins_certificate.txt')
    if f.is_file():
        twins=strict(f.read_bytes());repair=moment_repair(M,twins);write(out/'spectral_twins.json',twins)
    result=outcomes(rows);replays=replay_rows(M,rows);attacks=forge(M,rows)
    ledger,tip=chain(rows);write(out/'ledger.json',ledger)
    # Record exact local dependencies, including indirect imports. No source is executed from a capsule.
    root=Path(root).resolve();sources={};source_dir=out/'sources';source_dir.mkdir()
    for name,mod in sorted(sys.modules.items()):
        p=getattr(mod,'__file__',None)
        if p:
            p=Path(p).resolve()
            if p.is_file() and p.suffix=='.py' and (root==p.parent or root in p.parents):
                sources[str(p.relative_to(root))]=sha(p.read_bytes());dest=source_dir/p.name
                require(not dest.exists() or sha(dest.read_bytes())==sources[str(p.relative_to(root))],'source name collision');shutil.copyfile(p,dest)
    sources['protocol']=sha(Path(__file__).read_bytes());shutil.copyfile(__file__,source_dir/Path(__file__).name);write(out/'source_fingerprints.json',sources)
    summary=dict(version=VERSION,outcomes=result,replay=replays,forge_rejections=attacks,moment_repair=repair,seconds=time.perf_counter()-t,
        scope='Finite challenges only. General SAT completion uses bounded CDCL. No universal polynomial-time claim.')
    write(out/'summary.json',summary)
    files={p.relative_to(out).as_posix():sha(p.read_bytes()) for p in sorted(out.rglob('*')) if p.is_file()}
    manifest=dict(version=VERSION,files=files,ledger_tip=tip,plan_sha256=hash_obj(plan));write(out/'manifest.json',manifest);pin=hash_obj(manifest);(out/'PIN.txt').write_text(pin+'\n')
    require(verify(M,out,pin)['verified'],'sealed replay failed');return dict(**summary,manifest_sha256=pin)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent);sp=p.add_subparsers(dest='cmd',required=True)
    r=sp.add_parser('run');r.add_argument('--out',type=Path,required=True);r.add_argument('--seed',type=int,default=20261202);r.add_argument('--count',type=int,default=30)
    v=sp.add_parser('verify');v.add_argument('directory',type=Path);v.add_argument('--pin',required=True)
    a=sp.add_parser('freeze');a.add_argument('directory',type=Path);a.add_argument('archive',type=Path);a.add_argument('--pin',required=True)
    a=sp.add_parser('verify-freezer');a.add_argument('archive',type=Path);a.add_argument('--pin',required=True)
    opt=p.parse_args();M=load(opt.root)
    if opt.cmd=='run':require(1<=opt.count<=1000,'count outside allowed range');result=run(M,opt.root,opt.out,opt.seed,opt.count)
    elif opt.cmd=='verify':result=verify(M,opt.directory,opt.pin)
    elif opt.cmd=='verify-freezer':result=M['freezer'].verify(opt.archive,opt.pin)
    else:
        require(verify(M,opt.directory,opt.pin)['verified'],'unverified run');d=opt.directory.resolve()
        # The original Freezer can invoke the complete protocol replay, explicitly trusted.
        with tempfile.TemporaryDirectory() as t:
            plan=Path(t)/'plan.json';write(plan,[dict(id='ramanujan-semantic-replay',checker=d.name+'/sources/'+Path(__file__).name,args=['--root','@'+d.name+'/sources','verify','@'+d.name,'--pin',opt.pin],quick=True)])
            result=M['freezer'].freeze(d.parent,opt.archive,plan,scopes=(d.name,))
    print(json.dumps(result,indent=2,sort_keys=True,allow_nan=False))

if __name__=='__main__':main()
'''

# ========================================================================
# agent_gi_conjecture_generator.py
FILES['agent_gi_conjecture_generator.py'] = r'''#!/usr/bin/env python3
# Agent GI 11.0 | The Native Jones Mathematical Kernel
# Robert W. Jones | CornfieldLabs LLC | November 25, 2026 (Central Time)
# Original Agent GI Across Number Realms, June 2025, Symbolic Intelligence Lab.
# Research lineage: The Jones Spectral Order Cone; Beyond the Jones Spectral
# Order Cone; The Last Front (August 2026).
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# License: https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial uses not permitted by the license require separate authorization.
# Commercial licensing: cornfieldlabsllc@gmail.com
#
# HOW TO USE: copy this entire file, save as agent_gi11.py, run Python 3.
# python agent_gi11.py --demo
# python agent_gi11.py --selftest
# python agent_gi11.py --job examples/real_repeated_irrational_roots.json --out proof.json
# python agent_gi11.py --verify proof.json --expected examples/real_repeated_irrational_roots.json
# python agent_gi11.py --prize all --rh-limit 1000
# python agent_gi11.py --help
# To use with a Python-capable AI, supply this file and say: execute it;
# propose candidate inequalities, challenge them, repair them, certify them,
# and replay the certificates. State the exact mathematical domain of each
# result. Never promote finite experiments to unbounded theorems.
# Standard library only. No external proof assistant or runtime required.
# This is a research kernel, not a complete formalization of mathematics.
# Propose. Challenge. Repair. Prove. Certify. Verify.

"""Trusted syntax and elementary tableau rules for classical first-order logic.
No third-party dependencies. Terms and formulae are immutable tuples/strings.
Variables start with ?. User symbols cannot begin with @ (reserved witnesses).
"""
import re
from itertools import product
OPS={'not','and','or','implies','iff','forall','exists','='}

def parse(s):
    if not isinstance(s,str): raise ValueError('formula must be text')
    tokens=re.findall(r'\(|\)|[^\s()]+',s); i=0
    def read():
        nonlocal i
        if i>=len(tokens): raise ValueError('unexpected end')
        t=tokens[i]; i+=1
        if t=='(':
            a=[]
            while i<len(tokens) and tokens[i]!=')': a.append(read())
            if i==len(tokens) or not a: raise ValueError('invalid list')
            i+=1; return tuple(a)
        if t==')': raise ValueError('unexpected )')
        return t
    f=read()
    if i!=len(tokens): raise ValueError('trailing tokens')
    return f

def show(x): return x if isinstance(x,str) else '('+' '.join(map(show,x))+')'
def ident(x): return isinstance(x,str) and bool(re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*|[0-9]+',x)) and x not in OPS
def var(x): return isinstance(x,str) and bool(re.fullmatch(r'\?[A-Za-z_][A-Za-z_0-9]*',x))

def problem(axioms,goal):
    if type(axioms) is not list: raise ValueError('axioms must be a list')
    fs,ps={},{}
    def add(d,n,k):
        if not ident(n) or (n in d and d[n]!=k): raise ValueError('bad symbol or arity: '+str(n))
        d[n]=k
    def term(t,b):
        if isinstance(t,str):
            if var(t):
                if t not in b: raise ValueError('free variable: '+t)
            else: add(fs,t,0)
        else:
            if len(t)<2: raise ValueError('use bare constants')
            add(fs,t[0],len(t)-1)
            for z in t[1:]: term(z,b)
    def formula(f,b):
        if isinstance(f,str): add(ps,f,0); return
        op=f[0]; n=len(f)-1
        if op in {'forall','exists'}:
            if n!=2 or not var(f[1]): raise ValueError('invalid quantifier')
            formula(f[2],b|{f[1]})
        elif op=='not':
            if n!=1: raise ValueError('invalid not')
            formula(f[1],b)
        elif op in {'and','or','implies','iff'}:
            if n!=2: raise ValueError('binary connective')
            formula(f[1],b); formula(f[2],b)
        elif op=='=':
            if n!=2: raise ValueError('equality requires two terms')
            term(f[1],b); term(f[2],b)
        else:
            if n==0: raise ValueError('use bare zero-arity predicates')
            add(ps,op,n)
            for z in f[1:]: term(z,b)
    a=[parse(s) for s in axioms]; g=parse(goal)
    for f in a+[g]: formula(f,set())
    if set(fs)&set(ps): raise ValueError('function/predicate name collision')
    return a,g,fs,ps

def subst(f,x,t):
    # t is always ground; stopping at shadowing binders prevents capture.
    if isinstance(f,str): return t if f==x else f
    if f[0] in ('forall','exists'):
        return f if f[1]==x else (f[0],f[1],subst(f[2],x,t))
    return tuple(subst(z,x,t) for z in f)

def kind(sf):
    s,f=sf
    if isinstance(f,str): return 'atom'
    op=f[0]
    if op in ('forall','exists'): return 'gamma' if (op=='forall')==s else 'delta'
    if op=='not': return 'alpha'
    if op=='iff': return 'beta'
    if op=='and': return 'alpha' if s else 'beta'
    if op=='or': return 'beta' if s else 'alpha'
    if op=='implies': return 'beta' if s else 'alpha'
    return 'atom'

def expand(sf,t=None):
    s,f=sf; op=f[0]; k=kind(sf)
    if k in ('gamma','delta'): return [[(s,subst(f[2],f[1],t))]]
    if op=='not': return [[(not s,f[1])]]
    a,b=f[1:]
    if op=='iff': return [[(True,a),(s,b)],[(False,a),(not s,b)]]
    if op=='implies':
        return [[(False,a)],[(True,b)]] if s else [[(True,a),(False,b)]]
    return [[(s,a),(s,b)]] if k=='alpha' else [[(s,a)],[(s,b)]]

def ground(t,fs,constants):
    if isinstance(t,str): return t in constants or fs.get(t)==0
    return isinstance(t,tuple) and len(t)>1 and isinstance(t[0],str) and fs.get(t[0])==len(t)-1 and all(ground(z,fs,constants) for z in t[1:])

def append(branch,items):
    return branch+tuple(z for z in dict.fromkeys(items) if z not in branch)

def atom_parts(f): return (f,()) if isinstance(f,str) else (f[0],f[1:])

def closed(branch):
    # Ground equality congruence closure: all subterms from branch atoms.
    ss=set(branch)
    if any((not s,f) in ss for s,f in branch): return True
    atoms=[(s,*atom_parts(f)) for s,f in branch if kind((s,f))=='atom']
    terms=set()
    def visit(t):
        if t in terms: return
        terms.add(t)
        if isinstance(t,tuple):
            for a in t[1:]: visit(a)
    for s,p,args in atoms:
        for t in args: visit(t)
    parent={t:t for t in terms}
    def root(t):
        while parent[t]!=t:
            parent[t]=parent[parent[t]]; t=parent[t]
        return t
    def merge(a,b):
        a,b=root(a),root(b)
        if a==b: return False
        parent[a]=b; return True
    for s,p,args in atoms:
        if s and p=='=': merge(*args)
    change=True
    while change:
        change=False; seen={}
        for t in terms:
            if isinstance(t,tuple):
                key=(t[0],tuple(root(a) for a in t[1:]))
                if key in seen: change=merge(t,seen[key]) or change
                else: seen[key]=t
    seen=set()
    for s,p,args in atoms:
        a=tuple(root(t) for t in args)
        if p=='=':
            if not s and a[0]==a[1]: return True
        else:
            if (not s,p,a) in seen: return True
            seen.add((s,p,a))
    return False

def initial(a,g): return append((),[(True,f) for f in a]+[(False,g)])

def eval_formula(f,model,env=None):
    env={} if env is None else env; n=model['size']
    def tv(t):
        if isinstance(t,str): return env[t] if var(t) else model['functions'][t][0]
        ix=0
        for arg in t[1:]: ix=ix*n+tv(arg)
        return model['functions'][t[0]][ix]
    if isinstance(f,str): return bool(model['predicates'][f][0])
    op=f[0]
    if op in ('forall','exists'):
        values=(eval_formula(f[2],model,{**env,f[1]:i}) for i in range(n))
        return all(values) if op=='forall' else any(values)
    if op=='not': return not eval_formula(f[1],model,env)
    if op in ('and','or','implies','iff'):
        a=eval_formula(f[1],model,env); b=eval_formula(f[2],model,env)
        return {'and':a and b,'or':a or b,'implies':(not a) or b,'iff':a==b}[op]
    if op=='=': return tv(f[1])==tv(f[2])
    ix=0
    for t in f[1:]: ix=ix*n+tv(t)
    return bool(model['predicates'][op][ix])

def valid_model(m,fs,ps):
    if type(m) is not dict or set(m)!={'size','functions','predicates'}: return False
    n=m['size']
    if type(n) is not int or n<1: return False
    for table,sig,limit in ((m['functions'],fs,n),(m['predicates'],ps,2)):
        if type(table) is not dict or set(table)!=set(sig): return False
        for k,a in sig.items():
            v=table[k]
            if type(v) is not list or len(v)!=n**a or any(type(x) is not int or not 0<=x<limit for x in v): return False
    return True

"""Certificate kernel: no import of prover, no heuristic search.
Trusted dependencies: the shared syntax, local rules and ground equality closure.
A tableau is accepted only if every child required by each rule closes.
"""
import argparse,json
from pathlib import Path

def check(cert,expected_axioms=None,expected_goal=None):
    try:
        if type(cert) is not dict or set(cert)!={'axioms','goal','kind','evidence'}: return False
        if expected_axioms is not None and cert['axioms']!=expected_axioms: return False
        if expected_goal is not None and cert['goal']!=expected_goal: return False
        a,g,fs,ps=problem(cert['axioms'],cert['goal'])
        if cert['kind']=='countermodel':
            m=cert['evidence']; return valid_model(m,fs,ps) and all(eval_formula(f,m) for f in a) and not eval_formula(g,m)
        if cert['kind']!='tableau': return False
        nodes=cert['evidence']
        if type(nodes) is not list or not nodes: return False
        stack=[(initial(a,g),frozenset({'@0'}),0)]; seen=set()
        while stack:
            b,cs,idx=stack.pop()
            if type(idx) is not int or not 0<=idx<len(nodes) or idx in seen: return False
            seen.add(idx); node=nodes[idx]
            if type(node) is not dict: return False
            if set(node)=={'close'}:
                if node['close'] is not True or not closed(b): return False
                continue
            if set(node)!={'index','term','children'}: return False
            i=node['index']; children=node['children']
            if type(i) is not int or not 0<=i<len(b) or type(children) is not list: return False
            k=kind(b[i]); raw=node['term']; t=None
            if k=='atom': return False
            if k=='gamma':
                t=parse(raw)
                if not ground(t,fs,cs): return False
            elif k=='delta':
                t=parse(raw)
                if not isinstance(t,str) or not re.fullmatch(r'@[1-9][0-9]*',t) or t in cs: return False
                cs=cs|{t}
            elif raw is not None: return False
            branches=expand(b[i],t)
            if len(children)!=len(branches) or any(type(j) is not int or not idx<j<len(nodes) for j in children): return False
            stack.extend((append(b,additions),cs,child) for additions,child in zip(branches,children))
        return len(seen)==len(nodes)
    except (ValueError,TypeError,KeyError,IndexError,RecursionError,OverflowError,AttributeError): return False


"""Agent GI universal: bounded, fair-stage first-order tableau search.
Proof certificates are checked by check() before verdicts are issued.
"""
import argparse, itertools, json, sys, time
from pathlib import Path
from functools import lru_cache

class Budget(Exception): pass

def term_pool(fs,constants,weight,limit):
    # Positive symbol costs; newer witness constants cost more. For fixed
    # weight only finitely many terms exist even on an infinite tableau.
    levels=[[] for _ in range(weight+1)]
    for c in sorted(set(constants)|{f for f,a in fs.items() if a==0}):
        w=int(c[1:])+1 if c.startswith('@') else 1
        if w<=weight: levels[w].append(c)
    count=sum(map(len,levels))
    @lru_cache(None)
    def splits(total,k):
        if k==0: return ((),) if total==0 else ()
        return tuple((i,)+r for i in range(1,total-k+2) for r in splits(total-i,k-1))
    for w in range(2,weight+1):
        for f,a in sorted(fs.items()):
            if not a: continue
            for parts in splits(w-1,a):
                for args in itertools.product(*(levels[i] for i in parts)):
                    levels[w].append((f,*args)); count+=1
                    if limit is not None and count>limit: raise Budget('ground term pool')
    return [(w,t) for w in range(1,weight+1) for t in levels[w]]

def tableau(a,g,fs,weight,steps,term_limit,focused=False):
    count=0; nodes=[]
    stack=[(initial(a,g),frozenset(),frozenset(),frozenset({'@0'}),None,None)]
    try:
        while stack:
            b,done,used,cs,parent,slot=stack.pop()
            count+=1
            if count>steps: raise Budget('tableau steps')
            idx=len(nodes)
            if parent is not None: nodes[parent]['children'][slot]=idx
            if closed(b): nodes.append({'close':True}); continue
            pick=next((i for i,sf in enumerate(b) if i not in done and kind(sf) in ('alpha','beta','delta')),None)
            t=None
            if pick is not None:
                k=kind(b[pick]); done=done|{pick}
                if k=='delta':
                    t='@'+str(len(cs)); cs=cs|{t}
            else:
                pool=term_pool(fs,cs,weight,term_limit)
                # A finite bounded heuristic stage can prefer goal witnesses.
                # The unbounded fair schedule never uses this prioritization.
                if focused:
                    atoms=[sf[1] for sf in b if kind(sf)=='atom']
                    pool.sort(key=lambda wt:(-sum(show(wt[1]) in show(f) for f in atoms),wt[0],show(wt[1])))
                    opts=((j*3+i//max(1,len(b)),i,show(t),t) for i,sf in enumerate(b) if kind(sf)=='gamma' for j,(w,t) in enumerate(pool) if (i,t) not in used)
                else:
                    opts=((i+w,i,show(t),t) for i,sf in enumerate(b) if kind(sf)=='gamma' for w,t in pool if (i,t) not in used)
                best=min(opts,default=None)
                if best is None: return None,count
                _,pick,_,t=best; used=used|{(pick,t)}
            branches=expand(b[pick],t)
            nodes.append({'index':pick,'term':None if t is None else show(t),'children':[None]*len(branches)})
            for j in reversed(range(len(branches))):
                stack.append((append(b,branches[j]),done,used,cs,idx,j))
        return nodes,count
    except (Budget,RecursionError): return None,count

def models(a,g,fs,ps,max_size,max_models):
    tested=0
    for n in range(1,max_size+1):
        specs=[('functions',k,n**ar,n) for k,ar in sorted(fs.items())]+[('predicates',k,n**ar,2) for k,ar in sorted(ps.items())]
        # A flat mixed-radix counter avoids constructing the full model space.
        if sum(slots for _,_,slots,_ in specs)>100000: break
        ranges=[range(radix) for _,_,slots,radix in specs for _ in range(slots)]
        for flat in itertools.product(*ranges):
            if tested>=max_models: return None,tested
            tested+=1; m={'size':n,'functions':{},'predicates':{}}; pos=0
            for group,k,slots,_ in specs:
                m[group][k]=list(flat[pos:pos+slots]); pos+=slots
            if all(eval_formula(x,m) for x in a) and not eval_formula(g,m): return m,tested
    return None,tested

def solve(axioms,goal,max_weight=4,steps=2500,max_size=2,max_models=20000,term_limit=5000,allow_focus=True):
    a,g,fs,ps=problem(axioms,goal); tested=0; work=0
    # Small adversarial search first, proof search second, remaining model budget last.
    m,tested=models(a,g,fs,ps,max_size,min(256,max_models))
    def finish(kind,value):
        cert={'axioms':axioms,'goal':goal,'kind':kind,'evidence':value}
        if not check(cert,axioms,goal): raise RuntimeError('independent certificate rejected')
        return {'verdict':'PROVED' if kind=='tableau' else 'DISPROVED','certificate':cert,'tableau_nodes_visited':work,'models_tested':tested}
    if m is not None: return finish('countermodel',m)
    for w,focused in ([(max_weight,True)] if allow_focus and not any(fs.values()) else [])+[(w,False) for w in range(1,max_weight+1)]:
        p,n=tableau(a,g,fs,w,steps,term_limit,focused); work+=n
        if p is not None: return finish('tableau',p)
    if max_models>256:
        m,n=models(a,g,fs,ps,max_size,max_models); tested+=n
        if m is not None: return finish('countermodel',m)
    return {'verdict':'UNRESOLVED','tableau_nodes_visited':work,'models_tested':tested,'certificate':None}

def solve_unbounded(axioms,goal):
    """Dovetail increasing finite proof and finite-model budgets.
    May run forever. No guarantee of a finite countermodel for non-theorems.
    Resource limits of the host Python runtime still apply.
    """
    for stage in itertools.count(1):
        budget=2**(stage+7)
        result=solve(axioms,goal,max_weight=stage,steps=budget,max_size=stage,max_models=budget,term_limit=None,allow_focus=False)
        if result['verdict']!='UNRESOLVED': return result

def propose(axioms,goal):
    """A deliberately simple signature-driven proposal grammar; no proof claim."""
    _,_,fs,ps=problem(axioms,goal)
    out=[]
    for p,a in sorted(ps.items()):
        if a==1:
            out += [f'(forall ?x ({p} ?x))',f'(exists ?x ({p} ?x))']
        if a==2:
            out += [f'(forall ?x ({p} ?x ?x))',f'(forall ?x (not ({p} ?x ?x)))',f'(forall ?x (forall ?y (implies ({p} ?x ?y) ({p} ?y ?x))))',f'(forall ?x (forall ?y (forall ?z (implies (and ({p} ?x ?y) ({p} ?y ?z)) ({p} ?x ?z)))))']
    for f,a in sorted(fs.items()):
        if a==1:
            out += [f'(forall ?x (= ({f} ({f} ?x)) ?x))',f'(forall ?x (forall ?y (implies (= ({f} ?x) ({f} ?y)) (= ?x ?y))))',f'(forall ?y (exists ?x (= ({f} ?x) ?y)))']
        if a==2:
            out += [f'(forall ?x (= ({f} ?x ?x) ?x))',f'(forall ?x (forall ?y (= ({f} ?x ?y) ({f} ?y ?x))))',f'(forall ?x (forall ?y (forall ?z (= ({f} ({f} ?x ?y) ?z) ({f} ?x ({f} ?y ?z))))))']
    return list(dict.fromkeys(out))



# --- Agent GI 9: repair search and certificate audit ---
FALSE = '(exists ?x (not (= ?x ?x)))'

def repair_candidates(axioms, goal):
    """Generate a small repair vocabulary from the actual parsed signature."""
    _, _, fs, ps = problem(axioms, goal)
    out = propose(axioms, goal)
    for p, ar in sorted(ps.items()):
        if ar == 2:
            out += [f'(forall ?x (forall ?y (implies ({p} ?x ?y) (not ({p} ?y ?x)))))',
                    f'(forall ?x (forall ?y (forall ?z (not (and (and ({p} ?x ?y) ({p} ?y ?z)) ({p} ?z ?x))))))']
    return list(dict.fromkeys(out))


def repair(axioms, goal, candidates=None, max_additions=2, **budget):
    """Search subsets of an explicit candidate language, smallest first.
    Accept only proof + model of repaired axioms + countermodel for each
    immediate deletion. This proves inclusion minimality, not weakest
    logical assumption or global minimum outside the supplied language.
    """
    problem(axioms, goal)
    candidates = list(dict.fromkeys(repair_candidates(axioms, goal) if candidates is None else candidates))
    candidates = [x for x in candidates if x not in axioms and parse(x)!=parse(goal)]
    if max_additions < 0: raise ValueError('negative repair budget')
    for c in candidates: problem(axioms+[c], goal)
    cache = {}
    def test(sub):
        sub=tuple(sub)
        if sub not in cache:
            cache[sub]=solve(axioms+list(sub),goal,**budget)
        return cache[sub]
    base=test(())
    found=[]; ledger=[]
    if base['verdict']=='PROVED':
        return {'base':base,'repairs':[], 'search':[], 'status':'ALREADY_PROVED'}
    for k in range(1,min(max_additions,len(candidates))+1):
        for sub in itertools.combinations(candidates,k):
            if any(set(r['additions']) <= set(sub) for r in found): continue
            trial=test(sub)
            entry={'additions':list(sub),'verdict':trial['verdict']}
            ledger.append(entry)
            if trial['verdict']!='PROVED': continue
            # Nonvacuity: exhibit a finite model of the repaired theory.
            consistency=solve(axioms+list(sub),FALSE,**budget)
            entry['consistency']=consistency['verdict']
            if consistency['verdict']!='DISPROVED': continue
            deletions=[test(sub[:i]+sub[i+1:]) for i in range(len(sub))]
            entry['deletions']=[d['verdict'] for d in deletions]
            if not all(d['verdict']=='DISPROVED' for d in deletions): continue
            r={'additions':list(sub),'proof':trial['certificate'],
               'model':consistency['certificate'],
               'deletions':[d['certificate'] for d in deletions]}
            if not verify_repair(axioms,goal,r): raise RuntimeError('repair audit failed')
            found.append(r)
    return {'base':base,'repairs':found,'search':ledger,
            'status':'CERTIFIED_REPAIR' if found else 'NO_CERTIFIED_REPAIR_WITHIN_BUDGET'}

def verify_repair(axioms,goal,r):
    """Recheck evidence without invoking search; shared trusted logic."""
    try:
        sub=r['additions']; proof=r['proof']; model=r['model']; ds=r['deletions']
        if not sub or len(set(sub))!=len(sub) or len(ds)!=len(sub): return False
        if proof['kind']!='tableau' or not check(proof,axioms+sub,goal): return False
        if model['kind']!='countermodel' or not check(model,axioms+sub,FALSE): return False
        return all(d['kind']=='countermodel' and check(d,axioms+sub[:i]+sub[i+1:],goal)
                   for i,d in enumerate(ds))
    except (ValueError,TypeError,KeyError,IndexError): return False

def demo():
    # Distinct triangle prohibition is weaker than transitivity without asymmetry.
    base=['(forall ?x (not (R ?x ?x)))',
          '(forall ?x (forall ?y (implies (not (= ?x ?y)) (or (R ?x ?y) (R ?y ?x)))))']
    goal='(forall ?x (forall ?y (forall ?z (implies (and (R ?x ?y) (R ?y ?z)) (R ?x ?z)))))'
    asym='(forall ?x (forall ?y (implies (R ?x ?y) (not (R ?y ?x)))))'
    triangle='(forall ?x (forall ?y (forall ?z (not (and (and (R ?x ?y) (R ?y ?z)) (R ?z ?x))))))'
    r=repair(base,goal,[asym,triangle],max_additions=2,max_size=3,max_weight=4,steps=300000,max_models=3000)
    print('Original:',r['base']['verdict'])
    for e in r['search']: print(e)
    print('Certified repairs:',len(r['repairs']))
    for x in r['repairs']:
        print('Verified:',verify_repair(base,goal,x))
        print('Deletion countermodel sizes:',[d['evidence']['size'] for d in x['deletions']])
    return {'axioms':base,'goal':goal,'result':r}

# ============================================================
# AGENT GI 10: EXACT, SCOPED MILLENNIUM PROBLEM ADAPTERS
# ============================================================
from fractions import Fraction as F
from math import isqrt
import random

# Exact rational lower/upper enclosures. No floating-point comparison
# is used to decide a Lagarias inequality.
def exp_bounds(x, terms=24):
    if not 0 <= x < terms+2:
        raise ValueError('exponential series tail not bounded')
    t = s = F(1)
    for k in range(1,terms+1):
        t *= x/k; s += t
    first=t*x/(terms+1)
    return s, s+first/(1-x/(terms+2))

def log_bounds(x, terms=24):
    if x<1: raise ValueError('log input below one')
    z=(x-1)/(x+1); z2=z*z; t=z; s=F(0)
    for k in range(terms):
        s += 2*t/(2*k+1); t *= z2
    return s, s+2*t/((2*terms+1)*(1-z2))

def sigma_sieve(N):
    s=[0]*(N+1)
    for d in range(1,N+1):
        for n in range(d,N+1,d): s[n]+=d
    return s

def sigma_trial(n):
    return sum(d+(n//d if d*d!=n else 0) for d in range(1,isqrt(n)+1) if n%d==0)

def margin_bounds(hlo,hhi,sigma,terms):
    el,_=exp_bounds(hlo,terms); _,eu=exp_bounds(hhi,terms)
    ll,_=log_bounds(hlo,terms); _,lu=log_bounds(hhi,terms)
    return hlo+el*ll-sigma, hhi+eu*lu-sigma

def rh_scan(N=1000):
    if type(N)!=int or not 1<=N<=100000: raise ValueError('choose 1..100000')
    scale=1<<48; lower=upper=0; rows=[]; sig=sigma_sieve(N)
    for n in range(1,N+1):
        lower+=scale//n; upper+=(scale+n-1)//n
        a,b=F(lower,scale),F(upper,scale)
        if n==1: lo=hi=F(0); terms=24
        else:
            for terms in (24,48,96,192):
                lo,hi=margin_bounds(a,b,sig[n],terms)
                if lo>=0 or hi<0: break
        verdict='HOLDS' if lo>=0 else 'VIOLATED' if hi<0 else 'UNRESOLVED'
        # Compact rational bounds, rounded outwards to 1e-6.
        low=(lo*1000000).__floor__(); high=(hi*1000000).__ceil__()
        # Preserve the proof sign at finer scale in rare near-zero cases.
        rows.append([n,sig[n],lower,upper,terms,low,high,verdict])
    return {'kind':'rh_lagarias_range','limit':N,'scale':scale,'rows':rows}

def verify_rh(c):
    N=c['limit']; scale=c['scale']; rows=c['rows']
    if type(N)!=int or not 1<=N<=100000 or scale!=1<<48 or len(rows)!=N: return False
    lower=upper=0
    for n,row in enumerate(rows,1):
        if len(row)!=8 or row[0]!=n: return False
        _,sigma,l,u,terms,low,high,verdict=row
        lower+=scale//n; upper+=(scale+n-1)//n
        if (l,u)!=(lower,upper) or sigma!=sigma_trial(n) or terms not in (24,48,96,192): return False
        a,b=F(l,scale),F(u,scale)
        if n==1: lo=hi=F(0)
        else: lo,hi=margin_bounds(a,b,sigma,terms)
        want='HOLDS' if lo>=0 else 'VIOLATED' if hi<0 else 'UNRESOLVED'
        if verdict!=want or low!=(lo*1000000).__floor__() or high!=(hi*1000000).__ceil__(): return False
    return True

# SAT: a full binary branching proof with falsified-clause leaves.
# This checks a finite instance, not a complexity-class separation.
def pigeonhole(h):
    v=lambda i,j: i*h+j+1
    c=[[v(i,j) for j in range(h)] for i in range(h+1)]
    c += [[-v(i,j),-v(k,j)] for j in range(h) for i in range(h+1) for k in range(i+1,h+1)]
    return h*(h+1),c

def sat_search(n,clauses,budget=100000):
    nodes=0
    def visit(a):
        nonlocal nodes
        nodes+=1
        if nodes>budget: raise Budget('SAT node budget')
        active=[]
        for i,c in enumerate(clauses):
            if any(a.get(abs(l))==(l>0) for l in c): continue
            rest=[l for l in c if abs(l) not in a]
            if not rest: return 'UNSAT',{'conflict':i}
            active.append(rest)
        if not active: return 'SAT',{'assignment':[int(a.get(v,False)) for v in range(1,n+1)]}
        v=abs(min(active,key=len)[0]); kids=[]
        for b in (False,True):
            verdict,p=visit({**a,v:b})
            if verdict=='SAT': return verdict,p
            kids.append(p)
        return 'UNSAT',{'var':v,'children':kids}
    try: verdict,proof=visit({})
    except Budget: verdict,proof='UNRESOLVED',None
    return {'kind':'sat','n':n,'clauses':clauses,'verdict':verdict,'proof':proof,'nodes':nodes}

def verify_sat(c):
    n,clauses=c['n'],c['clauses']
    if type(n)!=int or n<1 or any(type(l)!=int or not 1<=abs(l)<=n for cl in clauses for l in cl): return False
    p=c['proof']
    if c['verdict']=='SAT':
        a=p['assignment']; return len(a)==n and all(type(v)==int and v in (0,1) for v in a) and all(any(a[abs(l)-1]==int(l>0) for l in cl) for cl in clauses)
    if c['verdict']!='UNSAT': return False
    stack=[(p,{})]; count=0
    while stack:
        x,a=stack.pop(); count+=1
        if set(x)=={'conflict'}:
            i=x['conflict']
            if type(i)!=int or not 0<=i<len(clauses) or not all(abs(l) in a and a[abs(l)]!=(l>0) for l in clauses[i]): return False
        elif set(x)=={'var','children'}:
            v=x['var']; ch=x['children']
            if type(v)!=int or not 1<=v<=n or v in a or len(ch)!=2: return False
            stack.extend((k,{**a,v:b}) for k,b in zip(ch,(False,True)))
        else: return False
    return count==c['nodes']

# Exact complex integers for Fourier-Galerkin energy transfer.
def ga(a,b): return (a[0]+b[0],a[1]+b[1])
def gm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def gc(a): return (a[0],-a[1])
def gs(a,k): return (a[0]*k,a[1]*k)
def gsum(it):
    out=(0,0)
    for a in it: out=ga(out,a)
    return out

def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def ns_measure(rows):
    u={tuple(k):tuple(tuple(z) for z in v) for k,v in rows}; zero=(0,0)
    if len(u)!=len(rows): raise ValueError('duplicate Fourier mode')
    for k,v in u.items():
        if len(k)!=3 or len(v)!=3 or any(type(x)!=int for x in k) or any(len(z)!=2 or any(type(x)!=int for x in z) for z in v): raise ValueError('bad Fourier data')
        if gsum(gs(z,a) for z,a in zip(v,k))!=zero or u.get(tuple(-x for x in k))!=tuple(gc(z) for z in v): raise ValueError('not real divergence-free')
    N={k:[zero]*3 for k in u}
    for p,v in u.items():
        for q,w in u.items():
            k=tuple(a+b for a,b in zip(p,q))
            if k not in N: continue
            dot=gsum(gs(z,a) for z,a in zip(v,q))
            for j in range(3): N[k][j]=ga(N[k][j],gm((0,1),gm(dot,w[j])))
    work=sum(gm(gc(v[j]),N[k][j])[0] for k,v in u.items() for j in range(3))
    diss=sum(sum(x*x for x in k)*sum(gm(gc(z),z)[0] for z in v) for k,v in u.items())
    return {'nonlinear_energy_transfer':work,'viscous_dissipation_at_nu_1':diss,'nonzero_nonlinear_modes':sum(any(z!=zero for z in v) for v in N.values())}

def ns_sample(seed):
    rng=random.Random(seed); rows=[]
    for k in [(1,0,0),(0,1,0),(1,1,0),(0,0,1),(1,0,1),(1,1,1)]:
        a=cross(k,[rng.randint(-3,3) for _ in range(3)]); b=cross(k,[rng.randint(-3,3) for _ in range(3)])
        rows.append([list(k),[[x,y] for x,y in zip(a,b)]]); rows.append([[-x for x in k],[[x,-y] for x,y in zip(a,b)]])
    return {'kind':'ns_fourier','rows':rows,'measurement':ns_measure(rows)}

# Elliptic curve local point counts, two independent counting methods.
def isprime(n): return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def bsd_sample(a,b,P=97):
    if 4*a**3+27*b*b==0: raise ValueError('singular curve')
    rows=[]
    for p in range(5,P+1):
        if not isprime(p) or (4*a**3+27*b*b)%p==0: continue
        trace=0
        for x in range(p):
            t=(x**3+a*x+b)%p; z=pow(t,(p-1)//2,p)
            trace-=(-1 if z==p-1 else z)
        rows.append([p,p+1-trace,trace])
    return {'kind':'bsd_local','a':a,'b':b,'prime_limit':P,'rows':rows}

def verify_bsd(c):
    a,b,P=c['a'],c['b'],c['prime_limit']; rows=[]
    if 4*a**3+27*b*b==0 or not 5<=P<=500: return False
    for p in range(5,P+1):
        if not isprime(p) or (4*a**3+27*b*b)%p==0: continue
        count=1+sum((y*y-x*x*x-a*x-b)%p==0 for x in range(p) for y in range(p)); trace=p+1-count
        if trace*trace>4*p: return False
        rows.append([p,count,trace])
    return rows==c['rows']

# Hodge: exact degree-two calculation for E_i x E_i, E_i=C/(Z+iZ).
PAIRS=list(itertools.combinations(range(4),2))
def wedge(a,b): return [a[i]*b[j]-a[j]*b[i] for i,j in PAIRS]
def rank_q(rows):
    a=[list(map(F,r)) for r in rows]; k=0
    if not a: return 0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None: continue
        a[k],a[i]=a[i],a[k]; t=a[k][j]; a[k]=[x/t for x in a[k]]
        for i in range(k+1,len(a)):
            t=a[i][j]; a[i]=[x-t*y for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a): break
    return k

def hodge_sample():
    e=[[int(i==j) for j in range(4)] for i in range(4)]
    # J* dx= -dy, J*dy=dx; similarly on second factor.
    je=[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]
    cols=[wedge(je[i],je[j]) for i,j in PAIRS]
    constraint=[[cols[j][i]-int(i==j) for j in range(6)] for i in range(6)]
    div=[wedge(e[0],e[1]),wedge(e[2],e[3]),wedge([-1,0,1,0],[0,-1,0,1]),wedge([0,1,1,0],[-1,0,0,1])]
    return {'kind':'hodge_Ei_square','constraint':constraint,'divisors':div,'invariant_dimension':6-rank_q(constraint),'divisor_rank':rank_q(div)}

# Yang-Mills: finite nonabelian Q8 gauge-invariance toy model.
# Not a continuum construction and not a mass-gap proof.
def qm(a,b):
    s=(1 if a*b>0 else -1); x,y=abs(a),abs(b)
    table=((1,2,3,4),(2,-1,4,-3),(3,-4,-1,2),(4,3,-2,-1))
    return s*table[x-1][y-1]
def qi(a): return a if abs(a)==1 else -a
def qprod(*xs):
    r=1
    for x in xs:r=qm(r,x)
    return r

def lattice_measure(links,gauge):
    sites=list(itertools.product(range(2),repeat=4)); idx={x:i for i,x in enumerate(sites)}
    def step(i,d):
        a=list(sites[i]); a[d]^=1; return idx[tuple(a)]
    if len(links)!=16 or any(len(v)!=4 for v in links) or len(gauge)!=16 or any(type(x)!=int or not 1<=abs(x)<=4 for x in gauge+[z for row in links for z in row]): raise ValueError('bad Q8 data')
    v=[[qprod(gauge[i],links[i][d],qi(gauge[step(i,d)])) for d in range(4)] for i in range(16)]
    before=after=0; mismatches=0
    for i in range(16):
        for a,b in itertools.combinations(range(4),2):
            def pl(U): return qprod(U[i][a],U[step(i,a)][b],qi(U[step(i,b)][a]),qi(U[i][b]))
            x,y=pl(links),pl(v); mismatches+=y!=qprod(gauge[i],x,qi(gauge[i]))
            before+=1-(x if abs(x)==1 else 0); after+=1-(y if abs(y)==1 else 0)
    return {'plaquettes':96,'action_before':before,'action_after':after,'conjugacy_mismatches':mismatches}

def ym_sample(seed):
    rng=random.Random(seed); g=[-4,-3,-2,-1,1,2,3,4]; U=[[rng.choice(g) for _ in range(4)] for _ in range(16)]; G=[rng.choice(g) for _ in range(16)]
    return {'kind':'ym_Q8_lattice','links':U,'gauge':G,'measurement':lattice_measure(U,G)}

# The research ledger deliberately cannot promote a finite pass to a
# universal theorem. The only prize-level implication encoded here is
# a rigorously negative Lagarias margin => RH false, using Lagarias 2002.
TRACKS={
 'rh':('All positive integers satisfy Lagarias inequality','Prove the bound uniformly or certify a negative margin.'),
 'pnp':('P=NP or P!=NP in the standard bit model','Universal polynomial-time SAT algorithm or unconditional lower bound; finite SAT certificates do not suffice.'),
 'ns':('Global smoothness or admissible blow-up for 3D Navier-Stokes','Control high-frequency tails and prove continuation or construct valid singularity; finite energy cancellation is not enough.'),
 'bsd':('Algebraic rank equals order of vanishing of L(E,s) at 1','Prove analytic and algebraic rank equality for every elliptic curve over Q; local counts do not determine rank alone.'),
 'hodge':('Rational Hodge classes are algebraic on smooth complex projective varieties','Extend beyond the explicit product of elliptic curves and prove the general cycle-class statement.'),
 'ym':('Construct nontrivial 4D quantum Yang-Mills with positive mass gap','Construct a continuum theory satisfying the required axioms and prove a uniform positive physical gap; finite Q8 gauge invariance is not enough.')}

def verify_prize_certificate(c):
    try:
        k=c['kind']
        if k=='rh_lagarias_range': return verify_rh(c)
        if k=='sat': return verify_sat(c)
        if k=='ns_fourier':
            m=ns_measure(c['rows']); return m==c['measurement'] and m['nonlinear_energy_transfer']==0
        if k=='bsd_local': return verify_bsd(c)
        if k=='hodge_Ei_square':
            if c!=hodge_sample(): return False
            return c['invariant_dimension']==c['divisor_rank']==4 and all(sum(a*b for a,b in zip(row,v))==0 for row in c['constraint'] for v in c['divisors'])
        if k=='ym_Q8_lattice':
            m=lattice_measure(c['links'],c['gauge']); return m==c['measurement'] and m['action_before']==m['action_after'] and m['conjugacy_mismatches']==0
        return False
    except (ValueError,KeyError,TypeError,IndexError,ArithmeticError,RecursionError,AttributeError): return False

KINDS={'rh':'rh_lagarias_range','pnp':'sat','ns':'ns_fourier','bsd':'bsd_local','hodge':'hodge_Ei_square','ym':'ym_Q8_lattice'}
def track_report(track,certs):
    if track not in TRACKS or not certs or any(c['kind']!=KINDS[track] or not verify_prize_certificate(c) for c in certs): raise ValueError('unverified or out-of-scope evidence')
    status='UNRESOLVED'
    if track=='rh' and any(row[-1]=='VIOLATED' for c in certs for row in c['rows']): status='RH_REFUTED_VIA_LAGARIAS'
    return {'target':TRACKS[track][0],'remaining_obligation':TRACKS[track][1],'prize_verdict':status,'certificates':certs}

def run_prizes(selected='all',N=1000):
    todo=list(TRACKS) if selected=='all' else [selected]; out={}
    for t in todo:
        if t=='rh': cs=[rh_scan(N)]
        elif t=='pnp': cs=[sat_search(*pigeonhole(h)) for h in range(1,5)]+[sat_search(3,[[1,2],[-1,3],[-2,-3]])]
        elif t=='ns': cs=[ns_sample(s) for s in range(12)]
        elif t=='bsd': cs=[bsd_sample(a,b) for a,b in [(-1,0),(-1,1),(-2,0),(0,1),(2,3)]]
        elif t=='hodge': cs=[hodge_sample()]
        elif t=='ym': cs=[ym_sample(s) for s in range(12)]
        out[t]=track_report(t,cs)
    return {'version':'10.0','tracks':out}

def verify_ledger(d):
    try:
        return set(d)=={'version','tracks'} and d['version']=='10.0' and bool(d['tracks']) and all(r==track_report(t,r['certificates']) for t,r in d['tracks'].items())
    except (ValueError,KeyError,TypeError,IndexError,AttributeError): return False

def summarize_prizes(d):
    for t,r in d['tracks'].items():
        cs=r['certificates']; print(t, r['prize_verdict'],len(cs),'verified certificates')
        if t=='rh':
            rows=cs[0]['rows']; print('  range',len(rows),'holds',sum(x[-1]=='HOLDS' for x in rows),'violations',sum(x[-1]=='VIOLATED' for x in rows),'unresolved',sum(x[-1]=='UNRESOLVED' for x in rows)); print('  closest positive-range lower margin:',min(rows[1:],key=lambda x:x[5]) if len(rows)>1 else rows[0])
        if t=='pnp': print('  SAT instances:',[(c['n'],c['verdict'],c['nodes']) for c in cs])
        if t=='ns': print('  nontrivial nonlinear examples:',sum(c['measurement']['nonzero_nonlinear_modes']>0 for c in cs))
        if t=='bsd': print('  local prime point counts:',sum(len(c['rows']) for c in cs))
        if t=='hodge': print('  invariant dimension / divisor rank:',cs[0]['invariant_dimension'],cs[0]['divisor_rank'])
        if t=='ym': print('  verified plaquette conjugacies:',sum(c['measurement']['plaquettes'] for c in cs))

# ============================================================
# DOMAIN-INDEPENDENT EXACT POLYNOMIAL LEMMA ENGINE
# ============================================================
# Input expressions are prefix S-expressions with +, -, *, ^,
# rational literals and declared real variables. Certificates establish
# polynomial identities or global nonnegativity as sums of squares.
def poly_expr(text,variables):
    if type(variables)!=list or len(set(variables))!=len(variables) or not all(ident(x) and not x.isdigit() for x in variables): raise ValueError('invalid variables')
    z=(0,)*len(variables)
    def add(a,b):
        r=dict(a)
        for k,v in b.items(): r[k]=r.get(k,F(0))+v
        return {k:v for k,v in r.items() if v}
    def mul(a,b):
        r={}
        for k,x in a.items():
            for l,y in b.items():
                t=tuple(i+j for i,j in zip(k,l)); r[t]=r.get(t,F(0))+x*y
        return {k:v for k,v in r.items() if v}
    def go(f):
        if isinstance(f,str):
            if f in variables: return {tuple(int(i==variables.index(f)) for i in range(len(z))):F(1)}
            v=F(f); return {z:v} if v else {}
        op,*a=f
        if op=='+' and a:
            r={}
            for x in a:r=add(r,go(x))
            return r
        if op=='-' and len(a) in (1,2): return add(go(a[0]) if len(a)==2 else {},{k:-v for k,v in go(a[-1]).items()})
        if op=='*' and a:
            r={z:F(1)}
            for x in a:r=mul(r,go(x))
            return r
        if op=='^' and len(a)==2 and isinstance(a[1],str) and a[1].isdigit() and int(a[1])<=32:
            r={z:F(1)}; b=go(a[0])
            for _ in range(int(a[1])):r=mul(r,b)
            return r
        raise ValueError('unsupported polynomial expression')
    return go(parse(text))

def poly_value(p,point):
    from math import prod
    return sum((c*prod(x**k for x,k in zip(point,m)) for m,c in p.items()),F(0))

def verify_algebra(c):
    try:
        v=c['variables']; relation=c['relation']; p=poly_expr(c['expression'],v); mode=c['mode']
        if mode=='identity': return relation=='=' and not p
        if mode=='counterexample':
            a=list(map(F,c['point'])); y=poly_value(p,a)
            return len(a)==len(v) and ((relation=='=' and y!=0) or (relation=='>=' and y<0))
        if mode=='sos' and relation=='>=':
            rhs={}
            for weight,square in c['squares']:
                w=F(weight)
                if w<0:return False
                t=poly_expr('(* '+str(w)+' (^ '+square+' 2))',v)
                for k,a in t.items(): rhs[k]=rhs.get(k,F(0))+a
            return p=={k:a for k,a in rhs.items() if a}
        return False
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError):return False

def algebra_solve(p):
    v=p['variables']; rel=p['relation']; expr=p['expression']; t=poly_expr(expr,v)
    if rel not in ('=','>='):raise ValueError('relation must be = or >= (expression compared to 0)')
    base={'variables':v,'relation':rel,'expression':expr}
    def result(c):
        if not verify_algebra(c):raise ValueError('algebra certificate rejected')
        return {'verdict':'DISPROVED' if c['mode']=='counterexample' else 'PROVED','certificate':c}
    if rel=='=' and not t:return result({**base,'mode':'identity'})
    # Challenge the conjecture by exact rational points.
    points=[0,1,-1,2,-2,F(1,2),F(-1,2)]
    for a in itertools.islice(itertools.product(points,repeat=len(v)),20000):
        y=poly_value(t,a)
        if (rel=='=' and y!=0) or (rel=='>=' and y<0):return result({**base,'mode':'counterexample','point':[str(x) for x in a]})
    if rel=='>=':
        squares=p.get('squares')
        if squares is None and all(c>=0 and all(k%2==0 for k in m) for m,c in t.items()):
            squares=[]
            for m,c in t.items():
                factors=[f'(^ {x} {k//2})' for x,k in zip(v,m) if k]
                squares.append([str(c),'(* '+ ' '.join(factors)+')' if factors else '1'])
        if squares is not None:
            c={**base,'mode':'sos','squares':squares}
            if verify_algebra(c):return result(c)
    return {'verdict':'UNRESOLVED','certificate':None}

def algebra_demo():
    p=[
      {'name':'Lagrange identity','variables':['x','y','z','w'],'relation':'=','expression':'(- (* (+ (^ x 2) (^ y 2)) (+ (^ z 2) (^ w 2))) (+ (^ (+ (* x z) (* y w)) 2) (^ (- (* x w) (* y z)) 2)))'},
      {'name':'Cauchy-Schwarz 2D','variables':['x','y','z','w'],'relation':'>=','expression':'(- (* (+ (^ x 2) (^ y 2)) (+ (^ z 2) (^ w 2))) (^ (+ (* x z) (* y w)) 2))','squares':[['1','(- (* x w) (* y z))']]},
      {'name':'Lagarias route logarithm derivative numerator','variables':['x'],'relation':'>=','expression':'(- (^ (+ x 1) 2) (* 4 x))','squares':[['1','(- x 1)']]},
      {'name':'false universal inequality','variables':['x','y'],'relation':'>=','expression':'(- (^ x 2) (^ y 2))'},
      {'name':'automatic monomial SOS','variables':['x','y'],'relation':'>=','expression':'(+ (^ x 4) (* 2 (^ x 2) (^ y 2)) (^ y 4))'}]
    return [{'name':x['name'],**algebra_solve(x)} for x in p]


# Inherited exact spectral and centered-arithmetic kernels.
import json
from fractions import Fraction as F
from functools import lru_cache


def Q(x):
    if type(x) not in (int, str, F):
        raise ValueError('Use integers or exact rational strings')
    return F(x)


def state(atoms, densities):
    A = [tuple(map(Q, z)) for z in atoms]
    D = [tuple(map(Q, z)) for z in densities]
    if any(x < 0 for x, w in A) or any(l < 0 or l >= r for l,r,d in D):
        raise ValueError('Invalid support')
    return A,D


def hinge(x):
    return max(F(0), x)


def potential(A,D,a):
    return (sum(w*hinge(x-a) for x,w in A) +
            sum(d*(hinge(r-a)**2-hinge(l-a)**2)/2 for l,r,d in D))


def knots(A,D):
    return sorted({F(0)} | {x for x,w in A} | {x for l,r,d in D for x in (l,r)})


def cone_certificate(atoms,densities):
    A,D = state(atoms,densities)
    K = knots(A,D)
    points = set(K)
    for l,r in zip(K,K[1:]):
        m=(l+r)/2
        # derivative at m and constant second derivative on (l,r)
        slope=-sum(w for x,w in A if x>m)
        slope-=sum(d*(hinge(v-m)-hinge(u-m)) for u,v,d in D)
        curv=sum(d for u,v,d in D if u<m<v)
        if curv>0:
            t=m-slope/curv
            if l<t<r: points.add(t)
    value,a=min((potential(A,D,t),t) for t in points)
    return dict(atoms=[[str(x),str(w)] for x,w in A],
                densities=[[str(x) for x in z] for z in D],
                minimum=str(value), witness=str(a),
                verdict='PROVED' if value>=0 else 'DISPROVED')


def verify_cone(c):
    # Alternative reconstruction via three samples per quadratic interval.
    try:
        A,D=state(c['atoms'],c['densities']); K=knots(A,D)
        values=[potential(A,D,x) for x in K]
        for l,r in zip(K,K[1:]):
            u,v,w=[potential(A,D,x) for x in (l,(l+r)/2,r)]
            b2=2*(u+w-2*v); b1=w-u-b2
            if b2>0 and 0 < -b1/(2*b2) < 1:
                values.append(u-b1*b1/(4*b2))
        mn=min(values); x=Q(c['witness'])
        return (x>=0 and potential(A,D,x)==mn==Q(c['minimum']) and
                c['verdict']==('PROVED' if mn>=0 else 'DISPROVED'))
    except (ValueError,TypeError,KeyError,ZeroDivisionError):
        return False


def propose_repairs(atoms,densities):
    A,D=state(atoms,densities); R=knots(A,D)[-1]+1
    return [cone_certificate(A+[(R,c)],D) for c in map(F,['0','1/16','1/8','1/4','1/2','1'])]


GRID=10**24


def outward(lo,hi):
    return F((lo*GRID).__floor__(),GRID), F((hi*GRID).__ceil__(),GRID)


def log_unit(x):
    z=(x-1)/(x+1); n=28
    s=2*sum(z**(2*k+1)/F(2*k+1) for k in range(n))
    return s,s+2*z**(2*n+1)/((2*n+1)*(1-z*z))


@lru_cache(None)
def log_integer(n):
    if type(n)!=int or n<1: raise ValueError('positive integer required')
    k=n.bit_length()-1
    l,u=log_unit(F(n,2**k)); a,b=log_unit(F(2))
    return outward(l+k*a,u+k*b)


@lru_cache(None)
def gamma_bounds():
    n=1024; h=sum(F(1,k) for k in range(1,n+1)); l,u=log_integer(n)
    return outward(h-u-F(1,n),h-l)


def prime_powers(N):
    is_prime=[True]*(N+1); out=[0]*(N+1)
    for p in range(2,N+1):
        if is_prime[p]:
            for k in range(p*p,N+1,p): is_prime[k]=False
            k=p
            while k<=N: out[k]=p; k*=p
    return out


def centered_bounds(N):
    # G(x)=sum Lambda(n)*(x/n-1)_+ - x log x + (1+gamma)*x.
    pp=prime_powers(N); gl,gu=gamma_bounds()
    rl=ru=sl=su=F(0); bounds=[]
    for n in range(1,N+1):
        rl,ru=outward(rl+sl,ru+su)
        l,u=log_integer(n)
        bounds.append(outward(rl-n*u+n*(1+gl),ru-n*l+n*(1+gu)))
        if pp[n]:
            l,u=log_integer(pp[n]); sl,su=outward(sl+l/n,su+u/n)
    return bounds


def arithmetic_certificate(N,c):
    c=Q(c)
    if type(N)!=int or N<2 or c<0: raise ValueError('N>=2, c>=0 required')
    B=centered_bounds(N); certified=0; unknown=[]; refuted=[]
    for n,(l,u) in enumerate(B,1):
        if (l>0 and l*l>c*c*n) or (u<0 and u*u>c*c*n): refuted.append(n)
    for n in range(1,N):
        # G is concave between integers: G''=-1/x.
        # Its upper deviation from the chord is at most 1/(8n).
        # Concavity of sqrt extends endpoint bounds to the whole interval.
        ok=True
        for k in (n,n+1):
            l,u=B[k-1]; v=max(F(0),-l,u+F(1,8*n))
            ok=ok and v*v<=c*c*k
        if ok: certified+=1
        else: unknown.append(n)
    verdict=('DISPROVED' if refuted else 'PROVED_ON_INTERVAL' if not unknown else 'UNRESOLVED')
    return dict(N=N,c=str(c),domain=[1,N],verdict=verdict,
                intervals_certified=certified,unresolved=unknown,counterexamples=refuted,
                global_RH='UNRESOLVED')


def spectral_demo(N=256):
    cones=propose_repairs([(2,-1)],[(0,2,2)])
    cones.append(cone_certificate([(1,1),(2,-2),(3,1)],[]))
    arithmetic=[arithmetic_certificate(N,c) for c in ['1/2','1','2','3']]
    return dict(cones=cones,arithmetic=arithmetic)


def spectral_verify(d):
    try:
        return (bool(d['cones']) and bool(d['arithmetic']) and
                all(verify_cone(c) for c in d['cones']) and
                all(c==arithmetic_certificate(c['N'],c['c']) for c in d['arithmetic']))
    except (TypeError,ValueError,KeyError,ZeroDivisionError): return False



# ============================================================
# NATIVE REAL ANALYSIS: exact polynomial arithmetic and Sturm witnesses.
# Coefficients are ascending. The empty tuple is the zero polynomial.
# The trusted rule: a nonzero real polynomial is nonnegative on a
# connected open interval iff its sign is positive somewhere and it has
# no interior real roots of odd multiplicity. Continuity handles endpoints.
# ============================================================
from math import comb, factorial
import hashlib
from collections import Counter


def pt(a):
    a=list(map(Q,a))
    while a and not a[-1]: a.pop()
    return tuple(a)


def pa(a,b):
    return pt((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
              for i in range(max(len(a),len(b))))


def ps(a,c): return pt(x*c for x in a)


def pm(a,b):
    if not a or not b: return ()
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return pt(out)


def pw(a,n):
    r=(F(1),)
    for _ in range(n): r=pm(r,a)
    return r


def pd(a): return pt(i*a[i] for i in range(1,len(a)))


def pe(a,x):
    r=F(0)
    for c in reversed(a): r=r*x+c
    return r


def pdiv(a,b):
    if not b: raise ZeroDivisionError('zero polynomial')
    q=[F(0)]*max(0,len(a)-len(b)+1)
    while a and len(a)>=len(b):
        k=len(a)-len(b); t=a[-1]/b[-1]; q[k]=t
        a=pa(a,(F(0),)*k+ps(b,-t))
    return pt(q),a


def pexact(a,b):
    q,r=pdiv(a,b)
    if r: raise ValueError('nonexact polynomial quotient')
    return q


def pgcd(a,b):
    while b: a,b=b,pdiv(a,b)[1]
    return ps(a,1/a[-1]) if a else ()


def pcompose(a,b):
    r=()
    for c in reversed(a): r=pa(pm(r,b),(c,))
    return r


def parity_factor(p):
    # Yun square-free decomposition: p = c * s^2 * o, with o square-free.
    c=p[-1]; f=ps(p,1/c); g=pgcd(f,pd(f)); w=pexact(f,g)
    s=o=(F(1),); i=1
    while len(w)>1:
        y=pgcd(w,g); z=pexact(w,y)
        s=pm(s,pw(z,i//2))
        if i%2: o=pm(o,z)
        w=y; g=pexact(g,y); i+=1
    return c,s,o


def sturm(p):
    if len(p)<2: return [p] if p else []
    seq=[p,pd(p)]
    while True:
        r=ps(pdiv(seq[-2],seq[-1])[1],-1)
        if not r: return seq
        # Positive rescaling preserves the sign sequence.
        seq.append(ps(r,1/abs(r[-1])))


def sign(x): return (x>0)-(x<0)


def variations(seq,at):
    if at in ('+inf','-inf'):
        signs=[sign(p[-1])*(-1 if at=='-inf' and (len(p)-1)%2 else 1)
               for p in seq]
    else: signs=[sign(pe(p,at)) for p in seq]
    signs=[s for s in signs if s]
    return sum(a!=b for a,b in zip(signs,signs[1:]))


def plist(p): return [str(x) for x in p]


def domain_transform(p,domain):
    if domain=={'kind':'real'}: return p,'real',lambda x:x
    if type(domain)!=dict: raise ValueError('invalid domain')
    if set(domain)=={'kind','lower'} and domain['kind']=='ray':
        a=Q(domain['lower']); return pcompose(p,(a,F(1))),'ray',lambda x:a+x
    if set(domain)=={'kind','lower','upper'} and domain['kind']=='interval':
        a,b=Q(domain['lower']),Q(domain['upper'])
        if a>=b: raise ValueError('interval must have positive length')
        d=max(0,len(p)-1); r=()
        for i,c in enumerate(p):
            r=pa(r,ps(pm(pw((a,b),i),pw((F(1),F(1)),d-i)),c))
        return r,'ray',lambda t:(a+b*t)/(1+t)
    raise ValueError('domain must be real, ray or interval')


def in_domain(x,d):
    return (d['kind']=='real' or d['kind']=='ray' and x>=Q(d['lower'])
            or d['kind']=='interval' and Q(d['lower'])<=x<=Q(d['upper']))


def root_signature(o,kind):
    # Strip zero roots at the finite boundary; they do not change signs
    # inside the positive ray. Sturm counts roots strictly inside it.
    if kind=='ray':
        while len(o)>1 and o[0]==0: o=o[1:]
    seq=sturm(o)
    return [variations(seq,'-inf' if kind=='real' else F(0)),
            variations(seq,'+inf')]


def root_bound(p):
    return F(2)+max((abs(x/p[-1]) for x in p[:-1]),default=F(0))


def negative_witness(p,o,kind,budget=512):
    # Rational counterexample construction. No floating-point search.
    B=root_bound(p); lo=-B if kind=='real' else F(0); hi=B
    if kind=='ray':
        if pe(p,lo)<0: return lo
        q=p
        while len(q)>1 and not q[0]: q=q[1:]
        lo=1/root_bound(tuple(reversed(q)))
    if pe(p,lo)<0: return lo
    if pe(p,hi)<0: return hi
    seq=sturm(o)
    if variations(seq,lo)==variations(seq,hi): return None
    for _ in range(budget):
        # A nonroot in the middle third. A degree-d polynomial cannot
        # vanish at d+1 distinct points; endpoints stay off the roots.
        d=len(p)
        t=next(lo+(hi-lo)*F(d+i,3*d) for i in range(d)
               if pe(p,lo+(hi-lo)*F(d+i,3*d))!=0)
        if pe(p,t)<0: return t
        if variations(seq,t)>variations(seq,hi): lo=t
        else: hi=t
    return None


def real_certificate(coefficients,domain):
    p=pt(coefficients); f,kind,back=domain_transform(p,domain)
    base={'coefficients':plist(p),'domain':domain}
    if not f: return {**base,'mode':'zero'}
    c,s,o=parity_factor(f); v=root_signature(o,kind)
    if c>0 and v[0]==v[1]:
        return {**base,'mode':'nonnegative','scale':str(c),'square':plist(s),
                'odd':plist(o),'variations':v}
    t=negative_witness(f,o,kind)
    if t is not None:
        x=back(t)
        if pe(p,x)<0: return {**base,'mode':'negative','point':str(x)}
    return None


def verify_real(c):
    try:
        p=pt(c['coefficients']); d=c['domain']; f,k,_=domain_transform(p,d)
        if c['mode']=='negative':
            x=Q(c['point']); return in_domain(x,d) and pe(p,x)<0
        if c['mode']=='zero': return not f
        if c['mode']!='nonnegative': return False
        a=Q(c['scale']); s,o=pt(c['square']),pt(c['odd'])
        if a<=0 or not s or not o or s[-1]!=1 or o[-1]!=1: return False
        if ps(pm(pm(s,s),o),a)!=f or pgcd(o,pd(o))!=(F(1),): return False
        v=root_signature(o,k)
        return c['variations']==v and v[0]==v[1]
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

# ============================================================
# NATIVE FUNCTIONAL ANALYSIS: rational quadratic-form certificates.
# Completing squares supplies a Gram decomposition or exact negative
# direction. A positive semidefinite form is nonnegative for every real
# vector, not merely for vectors used in the search.
# ============================================================

def matrix_q(rows):
    if type(rows)!=list or not rows: raise ValueError('nonempty matrix required')
    A=[list(map(Q,r)) for r in rows]; n=len(A)
    if any(len(r)!=n for r in A) or any(A[i][j]!=A[j][i] for i in range(n) for j in range(n)):
        raise ValueError('symmetric square matrix required')
    return A


def form(A,x):
    return sum((a*x[i]*x[j] for i,r in enumerate(A) for j,a in enumerate(r)),F(0))


def psd_certificate(rows):
    A=matrix_q(rows); R=[r[:] for r in A]; n=len(A); active=set(range(n)); terms=[]
    base={'matrix':[plist(r) for r in A]}
    while active:
        neg=next((i for i in sorted(active) if R[i][i]<0),None)
        pivot=next((i for i in sorted(active) if R[i][i]>0),None)
        if neg is not None or pivot is None:
            x=[F(0)]*n
            if neg is not None: x[neg]=1
            else:
                ij=next(((i,j) for i in sorted(active) for j in sorted(active) if i<j and R[i][j]),None)
                if ij is None: break
                i,j=ij; x[i]=1; x[j]=-sign(R[i][j])
            for p,w,v in reversed(terms):
                x[p]=-sum(v[j]*x[j] for j in range(n) if j!=p)
            return {**base,'mode':'negative','point':plist(x)}
        p=pivot; w=R[p][p]; v=[R[p][j]/w for j in range(n)]
        R=[[R[i][j]-w*v[i]*v[j] for j in range(n)] for i in range(n)]
        terms.append((p,w,v)); active.remove(p)
    return {**base,'mode':'psd','terms':[[str(w),plist(v)] for p,w,v in terms]}


def verify_psd(c):
    try:
        A=matrix_q(c['matrix']); n=len(A)
        if c['mode']=='negative':
            x=list(map(Q,c['point'])); return len(x)==n and form(A,x)<0
        if c['mode']!='psd': return False
        terms=[(Q(w),list(map(Q,v))) for w,v in c['terms']]
        return (all(w>0 and len(v)==n for w,v in terms) and
                all(A[i][j]==sum(w*v[i]*v[j] for w,v in terms)
                    for i in range(n) for j in range(n)))
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


def quadratic_matrix(variables,expression):
    p=poly_expr(expression,variables); n=len(variables)+1
    A=[[F(0)]*n for _ in range(n)]
    for m,c in p.items():
        ix=[i+1 for i,k in enumerate(m) for _ in range(k)]
        if len(ix)>2: raise ValueError('quadratic degree exceeded')
        i,j=([0]*(2-len(ix))+ix)
        if i==j: A[i][j]+=c
        else: A[i][j]+=c/2; A[j][i]+=c/2
    return A


def quadratic_certificate(v,e):
    A=quadratic_matrix(v,e); c=psd_certificate([plist(r) for r in A])
    if c['mode']=='negative':
        x=list(map(Q,c['point']))
        if not x[0]:
            # By continuity the negative homogeneous direction can be
            # perturbed to a vector whose first coordinate is nonzero.
            for k in range(1,1025):
                x[0]=F(1,2**k)
                if form(A,x)<0: break
            else: return None
        return {'variables':v,'expression':e,'mode':'negative','point':plist([z/x[0] for z in x[1:]])}
    return {'variables':v,'expression':e,'mode':'nonnegative','gram':c}


def verify_quadratic(c):
    try:
        v,e=c['variables'],c['expression']; A=quadratic_matrix(v,e)
        if c['mode']=='negative':
            x=list(map(Q,c['point'])); return len(x)==len(v) and poly_value(poly_expr(e,v),x)<0
        g=c['gram']
        return c['mode']=='nonnegative' and g['mode']=='psd' and matrix_q(g['matrix'])==A and verify_psd(g)
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

# ============================================================
# JONES SPECTRAL ORDER: infinite-support exponential density family.
# B(q)=sum c_k exp(-k q), k positive integers.
# S(a)=sum c_k exp(-k a)/k^2. Set y=exp(-a) in (0,1].
# The exact polynomial theorem replaces infinitely many thresholds.
# ============================================================

def exp_poly(rows):
    d={}
    for k,c in rows:
        if type(k)!=int or not 1<=k<=128: raise ValueError('integer decay 1..128 required')
        d[k]=d.get(k,F(0))+Q(c)/k**2
    return pt(d.get(i,F(0)) for i in range(max(d,default=0)+1))


def exp_certificate(rows):
    p=exp_poly(rows); c=real_certificate(plist(p),{'kind':'interval','lower':'0','upper':'1'})
    if c is None: return None
    return {'density':[[k,str(Q(w))] for k,w in rows],'polynomial':c}


def verify_exp(c):
    try:
        p=exp_poly(c['density']); r=c['polynomial']
        return (pt(r['coefficients'])==p and r['domain']=={'kind':'interval','lower':'0','upper':'1'}
                and verify_real(r) and (r['mode']!='negative' or Q(r['point'])>0))
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


def optimal_atom_repair(atoms,location):
    # For atomic states, the ratio -S(a)/(R-a) is fractional linear
    # between knots, hence its maximum occurs at a knot. At R beyond
    # the support, one atom of precisely this mass is a global repair.
    A,D=state(atoms,[]); R=Q(location); K=knots(A,D)
    if R<=K[-1]: raise ValueError('repair atom must be beyond support')
    w,a=max([(F(0),F(0))]+[(-potential(A,D,x)/(R-x),x) for x in K])
    cert=cone_certificate(A+[(R,w)],[])
    return {'atoms':[[str(x),str(y)] for x,y in A],'location':str(R),
            'mass':str(w),'witness':str(a),'repaired':cert}


def verify_atom_repair(c):
    try:
        A,D=state(c['atoms'],[]); R,w,a=map(Q,[c['location'],c['mass'],c['witness']]); r=c['repaired']
        return (R>knots(A,D)[-1] and w>=0 and 0<=a<R and
                (w==0 or potential(A,D,a)+w*(R-a)==0) and
                state(r['atoms'],r['densities'])==(A+[(R,w)],[]) and
                r['verdict']=='PROVED' and verify_cone(r))
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


def mixed_repair(atoms,densities,location,steps=16):
    # Safe upper/lower bracket on the optimal mass for mixed density.
    A,D=state(atoms,densities); R=Q(location); K=knots(A,D)
    if R<=K[-1] or type(steps)!=int or not 0<=steps<=100: raise ValueError('bad repair parameters')
    raw=cone_certificate(A,D); m=Q(raw['minimum'])
    hi=max(F(0),-m/(R-K[-1])); lo=F(0); bad=None
    good=cone_certificate(A+[(R,hi)],D)
    for _ in range(steps):
        mid=(lo+hi)/2; test=cone_certificate(A+[(R,mid)],D)
        if test['verdict']=='PROVED': hi=mid; good=test
        else: lo=mid; bad=test
    return {'atoms':[[str(x),str(w)] for x,w in A],
            'densities':[plist(z) for z in D],'location':str(R),
            'lower':str(lo),'upper':str(hi),'lower_refutation':bad,'upper_proof':good}


def verify_mixed_repair(c):
    try:
        A,D=state(c['atoms'],c['densities']); R,lo,hi=map(Q,[c['location'],c['lower'],c['upper']])
        def bound(r,w,v):
            return (state(r['atoms'],r['densities'])==(A+[(R,w)],D) and r['verdict']==v and verify_cone(r))
        return (R>knots(A,D)[-1] and 0<=lo<=hi and bound(c['upper_proof'],hi,'PROVED')
                and (lo==0 and c['lower_refutation'] is None or bound(c['lower_refutation'],lo,'DISPROVED')))
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

def exp_repair_polynomial(rows,k):
    p=exp_poly(rows)
    if type(k)!=int or not 1<=k<=128 or any(p[:k]):
        raise ValueError('repair decay must not exceed the slowest nonzero decay')
    return p[k:] if len(p)>k else ()


def exponential_repair(rows,k,steps=20):
    # Adding w*exp(-kq) changes the stop-loss polynomial by w*y^k/k^2.
    # Divide by y^k (positive for every finite threshold). The optimal
    # w is k^2 max(0,-min_{0<=y<=1} P(y)/y^k). The endpoint y=0
    # denotes a limit; a strict negative there persists for nearby y>0.
    q=exp_repair_polynomial(rows,k)
    if type(steps)!=int or not 0<=steps<=100: raise ValueError('bad repair budget')
    lo,y=max([(F(0),F(0))]+[(-k*k*pe(q,t),t) for t in (F(0),F(1))])
    hi=k*k*sum((-x for x in q if x<0),F(0)); hi=max(hi,lo)
    domain={'kind':'interval','lower':'0','upper':'1'}
    def prove(w): return real_certificate(plist(pa(q,(w/(k*k),))),domain)
    trial=prove(lo)
    if trial is None: return None
    if trial['mode']!='negative': hi=lo; upper=trial
    else:
        upper=prove(hi)
        if upper is None or upper['mode']=='negative': raise RuntimeError('safe repair rejected')
        for _ in range(steps):
            if lo==hi: break
            mid=(lo+hi)/2; c=prove(mid)
            if c is None: break
            if c['mode']!='negative': hi=mid; upper=c
            else:
                t=Q(c['point']); w=-k*k*pe(q,t)
                if w>lo: lo=w; y=t
    return {'density':[[a,str(Q(b))] for a,b in rows],'decay':k,
            'lower':str(lo),'upper':str(hi),'witness_y':str(y),'upper_proof':upper}


def verify_exponential_repair(c):
    try:
        k=c['decay']; q=exp_repair_polynomial(c['density'],k)
        lo,hi,y=map(Q,[c['lower'],c['upper'],c['witness_y']]); p=c['upper_proof']
        return (0<=lo<=hi and 0<=y<=1 and (lo==0 or lo==-k*k*pe(q,y))
                and p['domain']=={'kind':'interval','lower':'0','upper':'1'}
                and pt(p['coefficients'])==pa(q,(hi/(k*k),))
                and p['mode']!='negative' and verify_real(p))
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


# ============================================================
# CONVEX DUALITY AND COERCIVITY: pairing with normalized observables.
# phi(0)=phi'(0)=0; phi''>=k>=0; S>=0 implies
# integral phi dB >= k integral S = (k/2) integral q^2 dB.
# For the supported state families the moments are exact rational numbers.
# ============================================================

def moment(spec,n):
    if spec['kind']=='compact':
        A,D=state(spec['atoms'],spec['densities'])
        return sum((w*x**n for x,w in A),F(0))+sum((d*(r**(n+1)-l**(n+1))/(n+1) for l,r,d in D),F(0))
    if spec['kind']=='exponential':
        exp_poly(spec['density'])
        return sum((Q(w)*F(factorial(n),k**(n+1)) for k,w in spec['density']),F(0))
    raise ValueError('unknown spectral state')


def dual_certificate(spec,phi,k):
    p=pt(phi); k=Q(k)
    if k<0 or pe(p,F(0)) or pe(pd(p),F(0)): raise ValueError('normalized convex observable required')
    d=real_certificate(plist(pa(pd(pd(p)),(-k,))),{'kind':'ray','lower':'0'})
    s=cone_certificate(spec['atoms'],spec['densities']) if spec['kind']=='compact' else exp_certificate(spec['density'])
    if d is None or d['mode']=='negative' or s is None: return None
    if spec['kind']=='compact' and s['verdict']!='PROVED' or spec['kind']=='exponential' and s['polynomial']['mode']=='negative': return None
    val=sum((w*moment(spec,i) for i,w in enumerate(p)),F(0)); bound=k*moment(spec,2)/2
    return {'state':spec,'phi':plist(p),'curvature_floor':str(k),'curvature':d,
            'cone':s,'pairing':str(val),'lower_bound':str(bound)}


def verify_dual(c):
    try:
        p=pt(c['phi']); k=Q(c['curvature_floor']); d=c['curvature']; s=c['cone']; spec=c['state']
        if k<0 or pe(p,F(0)) or pe(pd(p),F(0)): return False
        if (d['mode']=='negative' or d['domain']!={'kind':'ray','lower':'0'} or
            pt(d['coefficients'])!=pa(pd(pd(p)),(-k,)) or not verify_real(d)): return False
        if spec['kind']=='compact':
            if s['verdict']!='PROVED' or state(s['atoms'],s['densities'])!=state(spec['atoms'],spec['densities']) or not verify_cone(s): return False
        elif spec['kind']=='exponential':
            if s['polynomial']['mode']=='negative' or exp_poly(s['density'])!=exp_poly(spec['density']) or not verify_exp(s): return False
        else: return False
        val=sum((w*moment(spec,i) for i,w in enumerate(p)),F(0)); bound=k*moment(spec,2)/2
        return Q(c['pairing'])==val and Q(c['lower_bound'])==bound and val>=bound>=0
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

# ============================================================
# NATIVE INDUCTION: polynomial sequence identities over all natural n.
# Certifies F(0)=0 and F(n+1)-F(n)=0 exactly as polynomials.
# The induction rule applies to the specific arithmetic statement.
# ============================================================

def induction_certificate(coefficients):
    p=pt(coefficients); delta=pa(pcompose(p,(F(1),F(1))),ps(p,-1))
    if pe(p,F(0))==0 and not delta:
        return {'coefficients':plist(p),'mode':'induction','base':'0','difference':[]}
    for n in range(len(p)+1):
        if pe(p,F(n))!=0: return {'coefficients':plist(p),'mode':'counterexample','n':n}
    return None


def verify_induction(c):
    try:
        p=pt(c['coefficients'])
        if c['mode']=='counterexample': return type(c['n'])==int and c['n']>=0 and pe(p,F(c['n']))!=0
        return (c['mode']=='induction' and Q(c['base'])==pe(p,F(0))==0 and
                pt(c['difference'])==pa(pcompose(p,(F(1),F(1))),ps(p,-1))==())
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

# More useful induction: certify closed form for an accumulated sequence
# sum_{k=0}^{n-1} g(k) = F(n) with F(0)=0 and F(n+1)-F(n)=g(n).
def sum_certificate(term,closed_form):
    g,p=pt(term),pt(closed_form); diff=pa(pcompose(p,(F(1),F(1))),ps(p,-1)); base={'term':plist(g),'closed_form':plist(p)}
    if pe(p,F(0))==0 and diff==g: return {**base,'mode':'induction','difference':plist(diff)}
    acc=F(0)
    for n in range(max(len(p),len(g)+1)+2):
        if acc!=pe(p,F(n)): return {**base,'mode':'counterexample','n':n}
        acc+=pe(g,F(n))
    return None


def verify_sum(c):
    try:
        g,p=pt(c['term']),pt(c['closed_form'])
        if c['mode']=='counterexample':
            n=c['n']; return type(n)==int and 0<=n<=100000 and sum(pe(g,F(k)) for k in range(n))!=pe(p,F(n))
        return c['mode']=='induction' and pe(p,F(0))==0 and pt(c['difference'])==pa(pcompose(p,(F(1),F(1))),ps(p,-1))==g
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


def discover_sum(term):
    # Exact triangular elimination of the finite-difference operator.
    g=pt(term); r=g; p=()
    while r:
        d=len(r); z=(F(0),)*d+(r[-1]/d,)
        p=pa(p,z); r=pa(r,ps(pa(pcompose(z,(F(1),F(1))),ps(z,-1)),-1))
    return sum_certificate(plist(g),plist(p))

# ============================================================
# CENTERED ARITHMETIC: rigorous finite continuous interval search.
# Sharpen the Euler constant enclosure with a convergent telescoping
# bound: 1/(2(n+1)) <= H_n-log n-gamma <= 1/(2n).
# Indeed d_k=log(1+1/k)-1/(k+1)=integral_0^1 (1-t)/((k+t)(k+1)) dt,
# bounded between 1/(2(k+1)^2) and 1/(2k(k+1)); sum and integral compare.
# ============================================================
@lru_cache(None)
def gamma_bounds():
    n=1024; h=sum(F(1,k) for k in range(1,n+1)); l,u=log_integer(n)
    return outward(h-u-F(1,2*n),h-l-F(1,2*(n+1)))


@lru_cache(maxsize=4)
def centered_bounds_cached(N): return centered_bounds(N)


def arithmetic_certificate(N,c):
    c=Q(c)
    if type(N)!=int or not 2<=N<=100000 or c<0: raise ValueError('2<=N<=100000 and c>=0 required')
    B=centered_bounds_cached(N); certified=0; unknown=[]; refuted=[]
    for n,(l,u) in enumerate(B,1):
        if (l>0 and l*l>c*c*n) or (u<0 and u*u>c*c*n): refuted.append(n)
    for n in range(1,N):
        if n==1:
            # On [1,2], the ramp term is identically zero and
            # G(x)/sqrt(x)=sqrt(x)*(1+gamma-log x) is positive and
            # decreasing: its derivative is (gamma-1-log x)/(2 sqrt x).
            # The certified gamma and log(2) bounds establish these signs.
            gl,gu=gamma_bounds(); _,log2hi=log_integer(2)
            if gl>=0 and gu<1 and log2hi<1+gl and 1+gu<=c:
                certified+=1; continue
        ok=True
        for k in (n,n+1):
            l,u=B[k-1]; v=max(F(0),-l,u+F(1,8*n)); ok=ok and v*v<=c*c*k
        if ok: certified+=1
        else: unknown.append(n)
    return {'N':N,'c':str(c),'domain':[1,N],'verdict':'DISPROVED' if refuted else 'PROVED_ON_INTERVAL' if not unknown else 'UNRESOLVED',
            'intervals_certified':certified,'unresolved':unknown,'counterexamples':refuted,'global_RH':'UNRESOLVED'}


def centered_discovery(N,steps=12):
    # Two separate searches: a lower bound requires a verified counterexample;
    # an upper bound requires a continuous-interval proof. UNKNOWN is not a
    # refutation. Brackets need not converge to zero width due to enclosures.
    if type(steps)!=int or not 0<=steps<=64: raise ValueError('bad step count')
    lo=F(0); hi=F(1); low=arithmetic_certificate(N,lo); high=arithmetic_certificate(N,hi)
    while high['verdict']!='PROVED_ON_INTERVAL':
        hi*=2; high=arithmetic_certificate(N,hi)
    a,b=lo,hi
    for _ in range(steps):
        mid=(a+b)/2; c=arithmetic_certificate(N,mid)
        if c['verdict']=='DISPROVED': lo=mid; low=c; a=mid
        else: b=mid
    a,b=lo,hi
    for _ in range(steps):
        mid=(a+b)/2; c=arithmetic_certificate(N,mid)
        if c['verdict']=='PROVED_ON_INTERVAL': hi=mid; high=c; b=mid
        else: a=mid
    return {'N':N,'lower':str(lo),'upper':str(hi),'refutation':low,'proof':high,'global_RH':'UNRESOLVED'}


def verify_centered(c):
    try:
        N=c['N']; lo,hi=Q(c['lower']),Q(c['upper']); a,b=c['refutation'],c['proof']
        return (0<=lo<hi and c['global_RH']=='UNRESOLVED' and a==arithmetic_certificate(N,lo)
                and b==arithmetic_certificate(N,hi) and a['verdict']=='DISPROVED' and b['verdict']=='PROVED_ON_INTERVAL')
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

def centered_extremum(N):
    # On [1,2], |G(x)|/sqrt(x) decreases from 1+gamma. On [2,N]
    # a verified 3/2 bound is strictly below 1+gamma. This gives an
    # exact symbolic supremum, not merely a grid maximum or decimal.
    a=arithmetic_certificate(N,'3/2'); gl,gu=gamma_bounds(); _,lu=log_integer(2)
    if gl>F(1,2) and gu<1 and lu<1+gl and set(a['unresolved'])<={1}:
        return {'N':N,'maximum':'1+EulerGamma','attained_at':'1',
                'gamma_interval':[str(gl),str(gu)],'remaining_bound':a,
                'global_RH':'UNRESOLVED'}
    return None


def verify_centered_extremum(c):
    try:
        gl,gu=gamma_bounds(); _,lu=log_integer(2); a=c['remaining_bound']
        return (c['maximum']=='1+EulerGamma' and c['attained_at']=='1' and
                c['gamma_interval']==[str(gl),str(gu)] and c['global_RH']=='UNRESOLVED' and
                gl>F(1,2) and gu<1 and lu<1+gl and
                a==arithmetic_certificate(c['N'],'3/2') and set(a['unresolved'])<={1})
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


# ============================================================
# REAL CALCULUS, OPERATOR INEQUALITIES, AND ALGEBRAIC GEOMETRY.
# These are native theorem rules with explicit, limited domains.
# ============================================================
def calculus_poly(job):
    p=pt(job['coefficients']); mode=job['property']; d=job['domain']
    if mode=='monotone': return [pd(p)]
    if mode=='convex': return [pd(pd(p))]
    if mode=='strong_convex':
        k=Q(job['constant'])
        if k<0: raise ValueError('negative curvature floor')
        return [pa(pd(pd(p)),(-k,))]
    if mode=='lipschitz':
        k=Q(job['constant'])
        if k<0: raise ValueError('negative Lipschitz constant')
        return [pa((k,),pd(p)),pa((k,),ps(pd(p),-1))]
    raise ValueError('unsupported calculus property')


def calculus_certificate(job):
    polys=calculus_poly(job); cs=[]
    for p in polys:
        c=real_certificate(plist(p),job['domain'])
        if c is None: return None
        cs.append(c)
    return {'checks':cs}


def verify_calculus(job,c):
    try:
        polys=calculus_poly(job); cs=c['checks']
        return len(cs)==len(polys) and all(pt(r['coefficients'])==p and r['domain']==job['domain'] and verify_real(r) for p,r in zip(polys,cs))
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


def rect(rows):
    if type(rows)!=list or not rows or not rows[0]: raise ValueError('nonempty rectangular matrix required')
    A=[list(map(Q,r)) for r in rows]
    if any(len(r)!=len(A[0]) for r in A): raise ValueError('ragged matrix')
    return A


def operator_matrix(job):
    A=rect(job['matrix']); k=Q(job['constant']); n=len(A[0]); mode=job['property']
    if k<0 or mode not in ('upper_norm','lower_norm'): raise ValueError('invalid operator bound')
    s=1 if mode=='upper_norm' else -1
    return [[s*(k*k*int(i==j)-sum(r[i]*r[j] for r in A)) for j in range(n)] for i in range(n)]


def hermitian_matrix(job):
    # Entries are [real, imaginary] rational pairs. Realification maps
    # z*Hz to [Re z, Im z]^T [[Re H,-Im H],[Im H,Re H]] [Re z, Im z].
    H=job['matrix']; n=len(H)
    if not n or any(len(r)!=n for r in H): raise ValueError('square matrix required')
    R=[[Q(z[0]) for z in r] for r in H]; I=[[Q(z[1]) for z in r] for r in H]
    if any(len(z)!=2 for r in H for z in r) or any(R[i][j]!=R[j][i] or I[i][j]!=-I[j][i] for i in range(n) for j in range(n)):
        raise ValueError('Hermitian matrix required')
    return [R[i]+[-x for x in I[i]] for i in range(n)]+[I[i]+R[i] for i in range(n)]


def poly_add_dict(a,b):
    c=dict(a)
    for m,x in b.items(): c[m]=c.get(m,F(0))+x
    return {m:x for m,x in c.items() if x}


def poly_mul_dict(a,b):
    c={}
    for m,x in a.items():
        for n,y in b.items():
            k=tuple(i+j for i,j in zip(m,n)); c[k]=c.get(k,F(0))+x*y
    return {m:x for m,x in c.items() if x}


def rational_linear_solve(A,b,n):
    # Solve a rectangular rational system by Gauss-Jordan elimination.
    M=[list(r)+[x] for r,x in zip(A,b)]; p=[]; k=0
    for j in range(n):
        i=next((i for i in range(k,len(M)) if M[i][j]),None)
        if i is None: continue
        M[k],M[i]=M[i],M[k]; t=M[k][j]; M[k]=[x/t for x in M[k]]
        for i in range(len(M)):
            if i==k or not M[i][j]: continue
            t=M[i][j]; M[i]=[x-t*y for x,y in zip(M[i],M[k])]
        p.append(j); k+=1
        if k==len(M): break
    if any(not any(r[:-1]) and r[-1] for r in M): return None
    x=[F(0)]*n
    for i,j in enumerate(p): x[j]=M[i][-1]
    return x


def monomials(n,d):
    if n==0:
        yield (); return
    for i in range(d+1):
        for tail in monomials(n-1,d-i): yield (i,)+tail


def monomial_text(m,v):
    terms=[f'(^ {x} {k})' for x,k in zip(v,m) if k]
    return '(* '+' '.join(terms)+')' if terms else '1'


def ideal_certificate(job):
    # A polynomial identity target=sum multiplier_i * generator_i proves
    # target vanishes on the common zero locus over any Q-algebra.
    v=job['variables']; target=poly_expr(job['target'],v); gs=[poly_expr(t,v) for t in job['generators']]
    d=job.get('degree',2)
    if type(d)!=int or not 0<=d<=8 or len(v)>8 or len(gs)>32: raise ValueError('ideal search budget exceeded')
    if not gs: raise ValueError('nonempty generator list required')
    if comb(len(v)+d,d)*len(gs)>600: return None
    ms=list(monomials(len(v),d)); cols=[poly_mul_dict(g,{m:F(1)}) for g in gs for m in ms]
    keys=sorted(set(target).union(*(set(c) for c in cols)))
    if len(keys)*len(cols)>200000: return None
    x=rational_linear_solve([[c.get(k,F(0)) for c in cols] for k in keys],[target.get(k,F(0)) for k in keys],len(cols))
    if x is None: return None
    multipliers=[]
    for i in range(len(gs)):
        terms=[f'(* {w} {monomial_text(m,v)})' for m,w in zip(ms,x[i*len(ms):(i+1)*len(ms)]) if w]
        multipliers.append('(+ '+' '.join(terms)+')' if terms else '0')
    return {'multipliers':multipliers}


def verify_ideal(job,c):
    try:
        v=job['variables']; gs=job['generators']; ms=c['multipliers']; out={}
        if not gs or len(gs)!=len(ms): return False
        for g,m in zip(gs,ms): out=poly_add_dict(out,poly_mul_dict(poly_expr(g,v),poly_expr(m,v)))
        return out==poly_expr(job['target'],v)
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

# ============================================================
# PROOF LEDGER: exact claim binding, separate evidence replay,
# deterministic SHA-256 identifiers, and explicit scope.
# A hash is an integrity identifier, not a proof or signature.
# ============================================================
SCOPES={
 'real':'Univariate rational polynomial on the specified real domain.',
 'psd':'Quadratic form on every real vector of the specified dimension.',
 'quadratic':'Quadratic polynomial on all real assignments.',
 'cone':'Every real threshold a>=0 for the supplied compact signed state.',
 'exponential':'Every real threshold a>=0 for the supplied exponentially decaying signed density.',
 'exponential_repair':'Certified optimal mass or bracket for a slow exponential repair of the supplied state.',
 'atomic_repair':'Optimal nonnegative mass at the fixed location for the supplied atomic state.',
 'mixed_repair':'Certified bracket for optimal mass at the fixed location for the supplied mixed state.',
 'dual':'Normalized polynomial observable and curvature floor for the supplied spectral state.',
 'centered_extremum':'Exact symbolic supremum of |G(x)|/sqrt(x) on the continuous interval [1,N].',
 'centered':'Continuous arithmetic interval [1,N]; no unbounded conclusion.',
 'sum':'All nonnegative integer n for the specified polynomial sum.',
 'discover_sum':'All nonnegative integer n for the specified polynomial summand.',
 'calculus':'Specified polynomial property on the specified real domain.',
 'operator':'Norm inequality for every vector of the specified finite-dimensional real space.',
 'hermitian':'Nonnegativity for every complex vector of the specified finite dimension.',
 'ideal':'Target vanishes on the common zero locus of the supplied polynomial equations.',
 'logic':'Classical first-order consequence of exactly the supplied axioms.',
 'repair':'Inclusion-minimal repair within the specified candidate language, with finite consistency witness.',
 'algebra':'Specified polynomial identity or inequality over real assignments.',
 'sat':'Satisfiability of the specified finite Boolean instance.',
 'millennium':'Scoped research certificates; no promotion to a global prize solution.'}


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()


def evidence_verdict(j,c):
    k=j['kind']
    if k=='real':
        if pt(c['coefficients'])==pt(j['coefficients']) and c['domain']==j['domain'] and verify_real(c): return 'DISPROVED' if c['mode']=='negative' else 'PROVED'
    elif k=='psd':
        if matrix_q(c['matrix'])==matrix_q(j['matrix']) and verify_psd(c): return 'DISPROVED' if c['mode']=='negative' else 'PROVED'
    elif k=='quadratic':
        if c['variables']==j['variables'] and c['expression']==j['expression'] and verify_quadratic(c): return 'DISPROVED' if c['mode']=='negative' else 'PROVED'
    elif k=='cone':
        if state(c['atoms'],c['densities'])==state(j['atoms'],j['densities']) and verify_cone(c): return c['verdict']
    elif k=='exponential':
        if exp_poly(c['density'])==exp_poly(j['density']) and verify_exp(c): return 'DISPROVED' if c['polynomial']['mode']=='negative' else 'PROVED'
    elif k=='exponential_repair':
        if exp_poly(c['density'])==exp_poly(j['density']) and c['decay']==j['decay'] and verify_exponential_repair(c): return 'CERTIFIED_OPTIMAL_REPAIR' if Q(c['lower'])==Q(c['upper']) else 'CERTIFIED_REPAIR_BRACKET'
    elif k=='atomic_repair':
        if state(c['atoms'],[])==state(j['atoms'],[]) and Q(c['location'])==Q(j['location']) and verify_atom_repair(c): return 'CERTIFIED_OPTIMAL_REPAIR'
    elif k=='mixed_repair':
        if state(c['atoms'],c['densities'])==state(j['atoms'],j['densities']) and Q(c['location'])==Q(j['location']) and verify_mixed_repair(c): return 'CERTIFIED_REPAIR_BRACKET'
    elif k=='dual':
        if c['state']==j['state'] and pt(c['phi'])==pt(j['phi']) and Q(c['curvature_floor'])==Q(j['curvature_floor']) and verify_dual(c): return 'PROVED'
    elif k=='centered_extremum':
        if c['N']==j['N'] and verify_centered_extremum(c): return 'PROVED_ON_INTERVAL'
    elif k=='centered':
        if c['N']==j['N'] and verify_centered(c): return 'CERTIFIED_INTERVAL_BRACKET'
    elif k in ('sum','discover_sum'):
        if pt(c['term'])==pt(j['term']) and (k=='discover_sum' or pt(c['closed_form'])==pt(j['closed_form'])) and verify_sum(c):
            if k=='discover_sum' and c['mode']!='induction': return None
            return 'PROVED' if c['mode']=='induction' else 'DISPROVED'
    elif k=='calculus':
        if verify_calculus(j,c):
            # Negative derivative witnesses at an endpoint imply a negative
            # derivative nearby in the interval, hence a property failure.
            return 'DISPROVED' if any(r['mode']=='negative' for r in c['checks']) else 'PROVED'
    elif k in ('operator','hermitian'):
        A=operator_matrix(j) if k=='operator' else hermitian_matrix(j)
        if matrix_q(c['matrix'])==A and verify_psd(c): return 'DISPROVED' if c['mode']=='negative' else 'PROVED'
    elif k=='ideal':
        if verify_ideal(j,c): return 'PROVED'
    elif k=='logic':
        if check(c,j['axioms'],j['goal']): return 'PROVED' if c['kind']=='tableau' else 'DISPROVED'
    elif k=='repair':
        candidates=j.get('candidates',repair_candidates(j['axioms'],j['goal']))
        candidates=[x for x in candidates if x not in j['axioms'] and parse(x)!=parse(j['goal'])]
        if c and all(set(r['additions'])<=set(candidates) and len(r['additions'])<=j.get('max_additions',2) and verify_repair(j['axioms'],j['goal'],r) for r in c): return 'CERTIFIED_REPAIR'
    elif k=='algebra':
        if all(c[x]==j[x] for x in ('variables','expression','relation')) and verify_algebra(c): return 'DISPROVED' if c['mode']=='counterexample' else 'PROVED'
    elif k=='sat':
        if c['n']==j['n'] and c['clauses']==j['clauses'] and verify_sat(c): return c['verdict']
    elif k=='millennium':
        if verify_ledger(c) and set(c['tracks'])==(set(TRACKS) if j['track']=='all' else {j['track']}) and ('rh' not in c['tracks'] or all(x['limit']==j.get('N',1000) for x in c['tracks']['rh']['certificates'])):
            return 'SCOPED_RESEARCH'
    return None


def solve_job(j):
    k=j['kind']; c=None
    if k not in SCOPES: raise ValueError('unknown job kind')
    if k=='real': c=real_certificate(j['coefficients'],j['domain'])
    elif k=='psd': c=psd_certificate(j['matrix'])
    elif k=='quadratic': c=quadratic_certificate(j['variables'],j['expression'])
    elif k=='cone': c=cone_certificate(j['atoms'],j['densities'])
    elif k=='exponential': c=exp_certificate(j['density'])
    elif k=='exponential_repair': c=exponential_repair(j['density'],j['decay'],j.get('steps',20))
    elif k=='atomic_repair': c=optimal_atom_repair(j['atoms'],j['location'])
    elif k=='mixed_repair': c=mixed_repair(j['atoms'],j['densities'],j['location'],j.get('steps',16))
    elif k=='dual': c=dual_certificate(j['state'],j['phi'],j['curvature_floor'])
    elif k=='centered_extremum': c=centered_extremum(j['N'])
    elif k=='centered': c=centered_discovery(j['N'],j.get('steps',12))
    elif k=='sum': c=sum_certificate(j['term'],j['closed_form'])
    elif k=='discover_sum': c=discover_sum(j['term'])
    elif k=='calculus': c=calculus_certificate(j)
    elif k in ('operator','hermitian'): c=psd_certificate([plist(r) for r in (operator_matrix(j) if k=='operator' else hermitian_matrix(j))])
    elif k=='ideal': c=ideal_certificate(j)
    elif k=='logic': c=solve(j['axioms'],j['goal'],**j.get('budget',{}))['certificate']
    elif k=='repair': c=repair(j['axioms'],j['goal'],j.get('candidates'),j.get('max_additions',2),**j.get('budget',{}))['repairs'] or None
    elif k=='algebra': c=algebra_solve(j)['certificate']
    elif k=='sat':
        n,cl=j['n'],j['clauses']
        if type(n)!=int or n<1 or any(type(l)!=int or not 1<=abs(l)<=n for a in cl for l in a): raise ValueError('invalid SAT job')
        r=sat_search(n,cl,j.get('budget',100000)); c=r if r['verdict']!='UNRESOLVED' else None
    elif k=='millennium': c=run_prizes(j['track'],j.get('N',1000))
    v='UNRESOLVED' if c is None else evidence_verdict(j,c)
    if v is None: raise RuntimeError('native verifier rejected generated evidence')
    r={'schema':'agent-gi11-v1','claim':j,'scope':SCOPES[k],'verdict':v,'evidence':c}
    return {**r,'sha256':digest(r)}


def verify_report(r,expected=None):
    try:
        if set(r)!={'schema','claim','scope','verdict','evidence','sha256'} or r['schema']!='agent-gi11-v1': return False
        if expected is not None and r['claim']!=expected: return False
        if digest({k:v for k,v in r.items() if k!='sha256'})!=r['sha256']: return False
        j=r['claim']; c=r['evidence']
        if r['scope']!=SCOPES[j['kind']]: return False
        if c is None: return r['verdict']=='UNRESOLVED'
        return evidence_verdict(j,c)==r['verdict'] and r['verdict'] is not None
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError,RecursionError): return False

# A compositional proof DAG. Each leaf is a verified native real-polynomial
# certificate. The only inference rules are nonnegative addition, product,
# and scaling. Every derived polynomial is reconstructed from its parents.
def verify_dag(d):
    try:
        if set(d)!={'schema','nodes','conclusion'} or d['schema']!='agent-gi11-real-dag-v1': return False
        proved={}
        for node in d['nodes']:
            i=node['id']; body={k:v for k,v in node.items() if k!='id'}
            if i!=digest(body) or i in proved: return False
            p=pt(node['coefficients']); dom=node['domain']; rule=node['rule']; domain_transform(p,dom)
            if rule=='leaf':
                c=node['certificate']
                if c['mode']=='negative' or not verify_real(c) or pt(c['coefficients'])!=p or c['domain']!=dom: return False
            elif rule in ('add','multiply','scale'):
                parents=[proved[x] for x in node['parents']]
                if any(d!=dom for _,d in parents): return False
                if rule=='scale':
                    a=Q(node['scalar'])
                    if len(parents)!=1 or a<0 or ps(parents[0][0],a)!=p: return False
                else:
                    if len(parents)!=2: return False
                    f=pa if rule=='add' else pm
                    if f(parents[0][0],parents[1][0])!=p: return False
            else: return False
            proved[i]=(p,dom)
        return bool(proved) and d['conclusion'] in proved
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError,RecursionError): return False


def dag_demo():
    dom={'kind':'real'}; nodes=[]
    def add_node(body):
        i=digest(body); nodes.append({'id':i,**body}); return i
    p=pt([1,-2,1]); q=pt([1,0,1]); r=pm(p,q)
    ids=[add_node({'rule':'leaf','coefficients':plist(x),'domain':dom,'certificate':real_certificate(plist(x),dom)}) for x in (p,q)]
    i=add_node({'rule':'multiply','coefficients':plist(r),'domain':dom,'parents':ids})
    return {'schema':'agent-gi11-real-dag-v1','nodes':nodes,'conclusion':i}

# ============================================================
# PRACTITIONER LAB: proposal, adversarial testing, verification.
# ============================================================
REAL={'kind':'real'}
RAY={'kind':'ray','lower':'0'}
UNIT={'kind':'interval','lower':'0','upper':'1'}


def example_jobs(N=1000):
    # The exponential example B=e^-q-8e^-2q+9e^-3q has
    # S(a)=e^-a(1-e^-a)^2, globally nonnegative despite signed density.
    E={'kind':'exponential','density':[[1,'1'],[2,'-8'],[3,'9']]}
    return [
      ('real_repeated_irrational_roots',{'kind':'real','coefficients':['4','0','-4','0','1'],'domain':REAL}),
      ('real_negative_between_roots',{'kind':'real','coefficients':['2','0','-3','0','1'],'domain':REAL}),
      ('real_halfline_odd_degree',{'kind':'real','coefficients':['0','1','-2','1'],'domain':RAY}),
      ('real_interval_nonnegative',{'kind':'real','coefficients':['0','1','-1'],'domain':UNIT}),
      ('real_interval_false',{'kind':'real','coefficients':['1/9','-1','1'],'domain':UNIT}),
      ('quadratic_auto_sos',{'kind':'quadratic','variables':['x','y'],'expression':'(+ (^ (- x y) 2) (^ (+ x 1) 2))'}),
      ('quadratic_false',{'kind':'quadratic','variables':['x','y'],'expression':'(+ (* x y) 1)'}),
      ('psd_singular',{'kind':'psd','matrix':[[1,2,3],[2,4,6],[3,6,9]]}),
      ('psd_indefinite',{'kind':'psd','matrix':[[2,1,0],[1,0,1],[0,1,0]]}),
      ('compact_signed_cone',{'kind':'cone','atoms':[[1,1],[2,-2],[3,1]],'densities':[]}),
      ('compact_failed_cone',{'kind':'cone','atoms':[[2,-1]],'densities':[[0,2,2]]}),
      ('exponential_cone',E),
      ('exponential_false',{'kind':'exponential','density':[[1,1],[2,-12],[3,9]]}),
      ('optimal_exponential_repair',{'kind':'exponential_repair','density':[[1,1],[2,-12],[3,9]],'decay':1}),
      ('optimal_atomic_repair',{'kind':'atomic_repair','atoms':[[1,1],[2,-2]],'location':'3'}),
      ('mixed_repair',{'kind':'mixed_repair','atoms':[[2,-1]],'densities':[[0,2,2]],'location':'3','steps':20}),
      ('dual_coercivity',{'kind':'dual','state':E,'phi':['0','0','1','0','1'],'curvature_floor':'2'}),
      ('centered_arithmetic',{'kind':'centered','N':N,'steps':12}),
      ('centered_exact_extremum',{'kind':'centered_extremum','N':N}),
      ('discover_sum_cubes',{'kind':'discover_sum','term':[0,0,0,1]}),
      ('sum_false',{'kind':'sum','term':[0,1],'closed_form':[0,0,1]}),
      ('strong_convexity',{'kind':'calculus','coefficients':[0,0,1,0,1],'property':'strong_convex','constant':'2','domain':REAL}),
      ('lipschitz_bound',{'kind':'calculus','coefficients':[0,0,1],'property':'lipschitz','constant':'2','domain':UNIT}),
      ('lipschitz_false',{'kind':'calculus','coefficients':[0,0,1],'property':'lipschitz','constant':'1','domain':UNIT}),
      ('operator_contraction',{'kind':'operator','matrix':[['3/5','4/5'],['-4/5','3/5']],'property':'upper_norm','constant':'1'}),
      ('operator_gap',{'kind':'operator','matrix':[[2,0],[0,3]],'property':'lower_norm','constant':'2'}),
      ('operator_false',{'kind':'operator','matrix':[[1,0],[0,3]],'property':'upper_norm','constant':'2'}),
      ('hermitian_positive',{'kind':'hermitian','matrix':[[[1,0],[0,1]],[[0,-1],[1,0]]]}),
      ('ideal_elimination',{'kind':'ideal','variables':['x','y'],'generators':['(- y (^ x 2))','(- (^ y 2) 1)'],'target':'(- (^ x 4) 1)','degree':2}),
      ('logic_injective',{'kind':'logic','axioms':['(forall ?x (= (f (f ?x)) ?x))'],'goal':'(forall ?x (forall ?y (implies (= (f ?x) (f ?y)) (= ?x ?y))))'}),
      ('logic_countermodel',{'kind':'logic','axioms':['(forall ?x (= (f (f ?x)) ?x))'],'goal':'(forall ?x (= (f ?x) ?x))'}),
      ('logic_repair',{'kind':'repair','axioms':['P'],'goal':'Q','candidates':['(implies P Q)'],'max_additions':1}),
      ('algebra_cauchy',{'kind':'algebra','variables':['x','y','z','w'],'relation':'>=','expression':'(- (* (+ (^ x 2) (^ y 2)) (+ (^ z 2) (^ w 2))) (^ (+ (* x z) (* y w)) 2))','squares':[['1','(- (* x w) (* y z))']]}),
      ('sat_unsat',{'kind':'sat','n':2,'clauses':[[1],[-1,2],[-2]]}),
      ('unresolved_ideal',{'kind':'ideal','variables':['x'],'generators':['(^ x 2)'],'target':'x','degree':2}),
      ('unresolved_logic',{'kind':'logic','axioms':['(forall ?y (exists ?x (= (f ?x) ?y)))'],'goal':'(forall ?x (forall ?y (implies (= (f ?x) (f ?y)) (= ?x ?y))))','budget':{'max_weight':2,'steps':150,'max_size':2,'max_models':100}}),
    ]


def proposal_lab(N=1000):
    # Propose a family of curvature and concentration hypotheses, then
    # attempt exact proofs or counterexamples. No statistical promotion.
    jobs=[]
    for c in range(-4,5):
        jobs.append((f'exponential_middle_{c}',{'kind':'exponential','density':[[1,1],[2,4*c],[3,9]]}))
    for c in range(0,7):
        jobs.append((f'quartic_curvature_{c}',{'kind':'calculus','coefficients':[0,0,2,0,1],'property':'strong_convex','constant':str(c),'domain':REAL}))
    jobs += [(f'centered_bound_{N}',{'kind':'centered','N':N,'steps':12})]
    return jobs


def run_jobs(jobs):
    out={}
    for name,j in jobs:
        r=solve_job(j)
        if not verify_report(r,j): raise RuntimeError('report replay failed: '+name)
        out[name]=r
    return out


def rehash(r):
    return {**r,'sha256':digest({k:v for k,v in r.items() if k!='sha256'})}


def selftest(N=1000,random_trials=120):
    import copy
    reports=run_jobs(example_jobs(N)); proposals=run_jobs(proposal_lab(N)); dag=dag_demo()
    if not verify_dag(dag): raise RuntimeError('proof DAG rejected')
    expected={
      'real_repeated_irrational_roots':'PROVED','real_negative_between_roots':'DISPROVED',
      'real_halfline_odd_degree':'PROVED','real_interval_nonnegative':'PROVED','real_interval_false':'DISPROVED',
      'quadratic_auto_sos':'PROVED','quadratic_false':'DISPROVED','psd_singular':'PROVED','psd_indefinite':'DISPROVED',
      'compact_signed_cone':'PROVED','compact_failed_cone':'DISPROVED','exponential_cone':'PROVED','exponential_false':'DISPROVED',
      'optimal_exponential_repair':'CERTIFIED_OPTIMAL_REPAIR','optimal_atomic_repair':'CERTIFIED_OPTIMAL_REPAIR','mixed_repair':'CERTIFIED_REPAIR_BRACKET','dual_coercivity':'PROVED',
      'centered_arithmetic':'CERTIFIED_INTERVAL_BRACKET','centered_exact_extremum':'PROVED_ON_INTERVAL','discover_sum_cubes':'PROVED','sum_false':'DISPROVED',
      'strong_convexity':'PROVED','lipschitz_bound':'PROVED','lipschitz_false':'DISPROVED','operator_contraction':'PROVED',
      'operator_gap':'PROVED','operator_false':'DISPROVED','hermitian_positive':'PROVED','ideal_elimination':'PROVED',
      'logic_injective':'PROVED','logic_countermodel':'DISPROVED','logic_repair':'CERTIFIED_REPAIR','algebra_cauchy':'PROVED','sat_unsat':'UNSAT',
      'unresolved_ideal':'UNRESOLVED','unresolved_logic':'UNRESOLVED'}
    assert {k:r['verdict'] for k,r in reports.items()}==expected
    rng=random.Random(1100); tests=Counter()
    # Construct polynomials with a known exact sign on R from products.
    # Square factors can have repeated irrational or rational roots.
    for i in range(random_trials):
        s=(F(1),); o=(F(1),)
        for _ in range(rng.randint(1,4)):
            a=rng.randint(-4,4); b=rng.randint(1,5)
            t=pt([a*a+b,2*a,1]); o=pm(o,t)
            s=pm(s,pt([rng.randint(-4,4),1]))
        p=pm(pm(s,s),o)
        if i%2: p=pm(p,pt([-rng.randint(1,4),1]))
        c=real_certificate(plist(p),REAL)
        assert c and verify_real(c) and (c['mode']=='negative')==bool(i%2)
        tests['known_polynomial_sign']+=1
        # Random symmetric matrices with guaranteed sign or constructed
        # negative eigen-direction, verified by exact decompositions.
        d=rng.randint(2,5); X=[[rng.randint(-3,3) for _ in range(d)] for _ in range(d)]
        A=[[sum(r[j]*r[k] for r in X) for k in range(d)] for j in range(d)]
        if i%2: A[0][0]=-1
        c=psd_certificate(A)
        assert verify_psd(c) and (c['mode']=='negative')==bool(i%2)
        tests['known_matrix_sign']+=1
        A=[[rng.randint(0,5),rng.randint(-4,4)] for _ in range(5)]
        D=[[0,3,rng.randint(-2,2)],[1,4,rng.randint(-2,2)]]
        c=cone_certificate(A,D); assert verify_cone(c)
        bad=copy.deepcopy(c); bad['minimum']=str(Q(c['minimum'])+1); assert not verify_cone(bad)
        tests['compact_crosscheck']+=1; tests['compact_corruption_rejected']+=1
        g=[rng.randint(-6,6) for _ in range(rng.randint(1,6))]
        c=discover_sum(g); assert c and c['mode']=='induction' and verify_sum(c)
        for n in range(8): assert pe(pt(c['closed_form']),F(n))==sum(pe(pt(g),F(k)) for k in range(n))
        tests['summation_crosscheck']+=1
    # Attack claim binding even after recalculating the hash.
    for name,r in reports.items():
        b=copy.deepcopy(r); b['scope']='UNIVERSAL ALL MATHEMATICS'; b=rehash(b)
        assert not verify_report(b); tests['scope_attack_rejected']+=1
        b=copy.deepcopy(r); b['verdict']='PROVED' if r['verdict']!='PROVED' else 'DISPROVED'; b=rehash(b)
        assert not verify_report(b); tests['verdict_attack_rejected']+=1
        b=copy.deepcopy(r); b['claim']['untrusted_change']=True; b=rehash(b)
        assert not verify_report(b,r['claim']); tests['expected_claim_attack_rejected']+=1
    # Mutate mathematically essential certificate fields and recompute hash.
    attacks=[('real_repeated_irrational_roots',lambda e:e['square'].__setitem__(0,'999')),
      ('real_negative_between_roots',lambda e:e.__setitem__('point','99')),
      ('psd_singular',lambda e:e['terms'][0].__setitem__(0,'-1')),
      ('exponential_cone',lambda e:e['density'][0].__setitem__(1,'-1')),
      ('optimal_exponential_repair',lambda e:e.__setitem__('upper','0')),
      ('optimal_atomic_repair',lambda e:e.__setitem__('mass','0')),
      ('mixed_repair',lambda e:e.__setitem__('upper','0')),
      ('dual_coercivity',lambda e:e.__setitem__('pairing','-1')),
      ('discover_sum_cubes',lambda e:e['closed_form'].__setitem__(0,'1')),
      ('centered_arithmetic',lambda e:e.__setitem__('global_RH','PROVED')),
      ('centered_exact_extremum',lambda e:e.__setitem__('N',e['N']+1)),
      ('ideal_elimination',lambda e:e['multipliers'].__setitem__(0,'0')),
      ('logic_injective',lambda e:e['evidence'].__setitem__(0,{'close':True})),
      ('logic_repair',lambda e:e[0].__setitem__('deletions',[])),
      ('sat_unsat',lambda e:e['proof'].__setitem__('var',0))]
    for name,f in attacks:
        b=copy.deepcopy(reports[name]); f(b['evidence']); b=rehash(b); assert not verify_report(b); tests['semantic_attack_rejected']+=1
    b=copy.deepcopy(dag); b['nodes'][-1]['coefficients']=['-1']; b['nodes'][-1]['id']=digest({k:v for k,v in b['nodes'][-1].items() if k!='id'}); b['conclusion']=b['nodes'][-1]['id']; assert not verify_dag(b); tests['dag_attack_rejected']+=1
    # The six historical adapters remain operational. Do not infer prizes.
    prizes=run_prizes('all',min(N,1000)); assert verify_ledger(prizes)
    for t,row in prizes['tracks'].items():
        b=copy.deepcopy(prizes); b['tracks'][t]['prize_verdict']='PROVED'; assert not verify_ledger(b); tests['false_prize_promotion_rejected']+=1
    tests['prize_certificates_replayed']=sum(len(r['certificates']) for r in prizes['tracks'].values())
    return {'summary':{'version':'11.0','example_verdicts':dict(Counter(r['verdict'] for r in reports.values())),
            'proposal_verdicts':dict(Counter(r['verdict'] for r in proposals.values())),
            'stress_tests':dict(tests),'dag_verified':True,'prize_statuses':{t:r['prize_verdict'] for t,r in prizes['tracks'].items()}},
            'reports':reports,'proposals':proposals,'dag':dag,'prizes':prizes}


def main():
    p=argparse.ArgumentParser(description='Agent GI 11 native mathematical discovery and certification kernel')
    g=p.add_mutually_exclusive_group()
    g.add_argument('--demo',action='store_true'); g.add_argument('--selftest',action='store_true')
    g.add_argument('--job'); g.add_argument('--verify'); g.add_argument('--verify-run'); g.add_argument('--verify-dag'); g.add_argument('--proposal-lab',action='store_true')
    g.add_argument('--prize',choices=['all',*TRACKS]); g.add_argument('--library',action='store_true'); g.add_argument('--write-examples')
    g.add_argument('--logic'); g.add_argument('--repair'); g.add_argument('--algebra'); g.add_argument('--sat'); g.add_argument('--propose')
    g.add_argument('--verify-prizes'); g.add_argument('--verify-logic'); g.add_argument('--verify-repair'); g.add_argument('--verify-algebra'); g.add_argument('--verify-sat'); g.add_argument('--algebra-demo',action='store_true')
    g.add_argument('--spectral-demo',action='store_true'); g.add_argument('--spectral-verify')
    p.add_argument('--expected'); p.add_argument('--rh-limit',type=int,default=1000); p.add_argument('--random-trials',type=int,default=120); p.add_argument('--out',default='gi11_results.json')
    args=p.parse_args()
    if not 2<=args.rh_limit<=100000 or not 0<=args.random_trials<=10000: p.error('invalid research budget')
    def load(path): return json.loads(Path(path).read_text(encoding='utf-8'))
    def verified(ok): print('REPLAY:',ok); return 0 if ok else 2
    if args.verify: return verified(verify_report(load(args.verify),load(args.expected) if args.expected else None))
    if args.verify_dag: return verified(verify_dag(load(args.verify_dag)))
    if args.verify_run:
        d=load(args.verify_run)
        return verified(bool(d['reports']) and bool(d['proposals']) and all(verify_report(r) for r in list(d['reports'].values())+list(d['proposals'].values())) and verify_dag(d['dag']) and verify_ledger(d['prizes']))
    if args.verify_prizes: return verified(verify_ledger(load(args.verify_prizes)))
    if args.verify_logic:
        d=load(args.verify_logic); return verified(check(d.get('certificate',d)))
    if args.verify_repair:
        d=load(args.verify_repair); rs=d['result']['repairs']; return verified(bool(rs) and all(verify_repair(d['axioms'],d['goal'],r) for r in rs))
    if args.verify_algebra:
        d=load(args.verify_algebra); cs=d if isinstance(d,list) else [d]; return verified(bool(cs) and all(verify_algebra(c.get('certificate',c)) for c in cs))
    if args.verify_sat: return verified(verify_sat(load(args.verify_sat)))
    if args.spectral_verify: return verified(spectral_verify(load(args.spectral_verify)))
    if args.library:
        print(json.dumps(SCOPES,indent=2)); return 0
    if args.write_examples:
        directory=Path(args.write_examples); directory.mkdir(parents=True,exist_ok=True)
        for n,j in example_jobs(args.rh_limit): (directory/(n+'.json')).write_text(json.dumps(j,indent=2)+'\n')
        print('Examples:',directory); return 0
    if args.job: d=solve_job(load(args.job)); print(d['verdict'],d['scope'])
    elif args.prize: d=run_prizes(args.prize,args.rh_limit); summarize_prizes(d)
    elif args.logic or args.repair or args.algebra or args.sat:
        k,path=next((k,getattr(args,k)) for k in ('logic','repair','algebra','sat') if getattr(args,k)); j=load(path); j['kind']=k; d=solve_job(j); print(d['verdict'])
    elif args.propose:
        j=load(args.propose); d=run_jobs([(str(i),{'kind':'logic','axioms':j['axioms'],'goal':x,'budget':j.get('budget',{})}) for i,x in enumerate(propose(j['axioms'],j['goal']))]); print([(k,r['verdict']) for k,r in d.items()])
    elif args.algebra_demo: d=algebra_demo(); print([(r['name'],r['verdict']) for r in d])
    elif args.spectral_demo: d=spectral_demo(args.rh_limit); print('Spectral replay:',spectral_verify(d))
    elif args.selftest: d=selftest(args.rh_limit,args.random_trials); print(json.dumps(d['summary'],indent=2))
    elif args.proposal_lab: d=run_jobs(proposal_lab(args.rh_limit)); print([(k,r['verdict']) for k,r in d.items()])
    else: d=run_jobs(example_jobs(args.rh_limit)); print('\n'.join(f'{k}: {r["verdict"]}' for k,r in d.items()))
    Path(args.out).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8'); return 0


# Reconstructed from the 11.1 extension printed in this conversation.
GI_CHAIN_SCHEMA='gi11-infinite-chain-v1'
GI_ERRORS=(ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError,RecursionError)
def gi_induction_goals(goal):
    f=parse(goal)
    if not isinstance(f,tuple) or len(f)!=3 or f[0]!='forall' or not var(f[1]): raise ValueError('induction requires (forall ?n P)')
    v,body=f[1:]
    return show(subst(body,v,'0')),show(('forall',v,('implies',body,subst(body,v,('S',v)))))
def gi_logic_proof(cert,axioms,goal):
    return isinstance(cert,dict) and cert.get('kind')=='tableau' and check(cert,axioms,goal)
def gi_verify_chain(c,expected=None):
    try:
        if set(c)!={'schema','foundation','axioms','goal','steps'} or c['schema']!=GI_CHAIN_SCHEMA or c['foundation'] not in ('FOL','NAT'):return False
        if expected is not None and any(c[k]!=expected[k] for k in ('foundation','axioms','goal')):return False
        ctx=list(c['axioms']);problem(c['axioms'],c['goal']);steps=c['steps']
        if not isinstance(steps,list) or not steps:return False
        for s in steps:
            g=s['goal'];problem(ctx,g)
            if s['rule']=='logic':
                if set(s)!={'rule','goal','proof'} or not gi_logic_proof(s['proof'],ctx,g):return False
            elif s['rule']=='induction':
                if c['foundation']!='NAT' or set(s)!={'rule','goal','base','step'}:return False
                b,t=gi_induction_goals(g)
                if not gi_logic_proof(s['base'],ctx,b) or not gi_logic_proof(s['step'],ctx,t):return False
            else:return False
            ctx.append(g)
        return steps[-1]['goal']==c['goal']
    except GI_ERRORS:return False
def gi_build_chain(j):
    foundation,axioms,goal=(j[k] for k in ('foundation','axioms','goal'))
    if foundation not in ('FOL','NAT'):raise ValueError('unknown foundation')
    problem(axioms,goal);ctx=list(axioms);plan=j.get('plan',[{'rule':'logic','goal':goal}]);steps=[]
    if not isinstance(plan,list) or not plan or plan[-1]['goal']!=goal:raise ValueError('invalid plan')
    def attempt(g):
        r=solve(list(ctx),g,**j.get('budget',{}));return r['certificate'] if r['verdict']=='PROVED' else None
    for s in plan:
        g=s['goal'];problem(ctx,g)
        if s['rule']=='logic':
            p=attempt(g)
            if p is None:return None
            row={'rule':'logic','goal':g,'proof':p}
        elif s['rule']=='induction' and foundation=='NAT':
            b,t=gi_induction_goals(g);bp,sp=attempt(b),attempt(t)
            if bp is None or sp is None:return None
            row={'rule':'induction','goal':g,'base':bp,'step':sp}
        else:raise ValueError('unsupported rule')
        steps.append(row);ctx.append(g)
    c={'schema':GI_CHAIN_SCHEMA,'foundation':foundation,'axioms':axioms,'goal':goal,'steps':steps}
    if not gi_verify_chain(c,j):raise RuntimeError('chain rejected')
    return c
GI_GLOBAL_CHECKERS={'native_chain':gi_verify_chain}
GI_PRIZE_ROUTES={}
def gi_verify_global(track,c):
    try:
        if set(c)!={'kind','route','proof'} or c['kind']!='gi_global_proof':return None
        r=GI_PRIZE_ROUTES[c['route']]
        if r['track']!=track or r['resolution'] not in ('PROVED','DISPROVED') or not isinstance(r['statement'],str) or not r['statement']:return None
        if GI_GLOBAL_CHECKERS[r['checker']](c['proof'],r['target']) is not True:return None
        return r['resolution']
    except GI_ERRORS:return None
_gi11_scoped_track_report=track_report
def track_report(track,certs):
    if track not in TRACKS or not isinstance(certs,list) or not certs:raise ValueError('invalid track or missing evidence')
    scoped=[c for c in certs if c['kind']!='gi_global_proof'];gp=[c for c in certs if c['kind']=='gi_global_proof']
    if not gp:return _gi11_scoped_track_report(track,certs)
    row=_gi11_scoped_track_report(track,scoped) if scoped else {'target':TRACKS[track][0],'remaining_obligation':TRACKS[track][1],'prize_verdict':'UNRESOLVED','certificates':[]}
    results={gi_verify_global(track,c) for c in gp}
    if None in results or len(results)!=1:raise ValueError('invalid global proof')
    status=results.pop()
    if row['prize_verdict']=='RH_REFUTED_VIA_LAGARIAS' and status!='DISPROVED':raise ValueError('conflict')
    row.update(prize_verdict=status,remaining_obligation='None for the registered conclusion.',global_conclusions=sorted({GI_PRIZE_ROUTES[c['route']]['statement'] for c in gp}),certificates=certs)
    return row
def gi_attach_global(ledger,track,certificate):
    if not verify_ledger(ledger):raise ValueError('invalid existing ledger')
    rows=dict(ledger['tracks']);rows[track]=track_report(track,rows.get(track,{}).get('certificates',[])+[certificate]);out={'version':ledger['version'],'tracks':rows}
    if not verify_ledger(out):raise RuntimeError('ledger replay failed')
    return out


# ============================================================
# AGENT GI 11.2: NATIVE MELLIN / ZETA ANALYSIS
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Insert before the final __main__ guard of Agent GI 11.1.
# No external dependencies. Analytic lemmas stated below are
# trusted mathematical rules, not mechanically derived here.
# ============================================================
from fractions import Fraction as RQ
from math import factorial as rh_factorial

RH_FUNCTION = 'centered_von_mangoldt_ramp_v1'
RH_ROUTE = 'rh_centered_dyadic_mellin_v1'
RH_TARGET = {'function': RH_FUNCTION, 'conclusion': 'RH'}
RH_ERRORS = (ValueError, TypeError, KeyError, IndexError,
             ArithmeticError, AttributeError, RecursionError)


def rh_q(x):
    if type(x) not in (int, str, RQ):
        raise ValueError('exact rational required')
    return RQ(x)


def rh_poly(a):
    a = list(map(rh_q, a))
    while a and not a[-1]:
        a.pop()
    return tuple(a)


def rh_add(a, b):
    return rh_poly((a[i] if i < len(a) else 0)
                   + (b[i] if i < len(b) else 0)
                   for i in range(max(len(a), len(b))))


def rh_mul(a, b):
    if not a or not b:
        return ()
    r = [RQ(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i+j] += x*y
    return rh_poly(r)


def rh_pow(a, n):
    r = (RQ(1),)
    for _ in range(n):
        r = rh_mul(r, a)
    return r


def rh_derivative(a):
    return rh_poly(i*a[i] for i in range(1, len(a)))


def rh_rational_zero(terms):
    # A sum of rational functions is identically zero iff its
    # common numerator vanishes. Identity away from poles.
    num, den = (), (RQ(1),)
    for a, b in terms:
        a, b = rh_poly(a), rh_poly(b)
        if not b:
            return False
        num = rh_add(rh_mul(num, b), rh_mul(a, den))
        den = rh_mul(den, b)
    return not num


def rh_mellin_power_log(a, k):
    # Integral from 1 to infinity of x^(a-s-1) log(x)^k.
    # Trusted rule: integration and differentiation under the
    # integral for Re(s)>a. Check rational recurrence -d/ds.
    a = rh_q(a)
    if type(k) is not int or not 0 <= k <= 64:
        raise ValueError('log power must be 0..64')
    base = (-a, RQ(1))
    n, d = (RQ(1),), base
    for j in range(k):
        nn = (RQ(rh_factorial(j+1)),)
        dd = rh_pow(base, j+2)
        # nn/dd = -(n/d)' = (n*d' - n'*d)/d^2.
        if not rh_rational_zero([
            (nn, dd),
            (rh_mul(rh_derivative(n), d), rh_mul(d, d)),
            (rh_mul(tuple(-v for v in n), rh_derivative(d)),
             rh_mul(d, d))
        ]):
            raise ArithmeticError('Mellin recurrence failed')
        n, d = nn, dd
    return {'power': str(a), 'log_power': k,
            'numerator': list(map(str, n)),
            'denominator': list(map(str, d)),
            'half_plane': str(a)}


def rh_algebra_checks():
    s, t = (0, 1), (-1, 1)  # s and s-1
    st = rh_mul(s, t)
    return {
        'ramp_kernel': rh_rational_zero([
            ([1], t), ([-1], s), ([-1], st)]),
        'log_center': rh_mellin_power_log(1, 1),
        'ode_pole_cancellation': rh_rational_zero([
            (s, t), ([-1], t), ([-1], [1])]),
        # 1/(s-1)-1/s is unchanged under s -> 1-s.
        'theta_polar_reflection': rh_rational_zero([
            ([1], t), ([-1], s), ([-1], (0, -1)),
            ([1], (1, -1))])
    }


def rh_elementary_envelope(proof):
    # For j>=0 and 2^j<=x<=2^(j+1), put t=j+1.
    # Lambda(n)<=log(n)<=t; H_floor(x)<=t+1.
    # Thus |G(x)|<=x*(t^2+2*t+2)<=5*x*t^2.
    # Integrating dx/x on this block gives <=10*t^2*2^j.
    # 5*t^2-(t^2+2*t+2)=(t-1)*(4*t+2)>=0.
    if proof != {'rule': 'elementary-v1'}:
        return None
    if rh_add((0, -2, 4), (-2,)) != rh_mul((-1, 1), (2, 4)):
        return None
    return {'function': RH_FUNCTION, 'C': '10',
            'alpha': '1', 'degree': 2}


# Only trusted, source-defined proof checkers may enter this registry.
# Each must prove the actual dyadic envelope for G, for EVERY j>=0.
# Do not register a checker that accepts an asserted exponent or a
# finite list of verified blocks as a proof of the infinite envelope.
GI_RH_BOUND_RULES = {'elementary-v1': rh_elementary_envelope}


def rh_verify_bound(proof):
    try:
        e = GI_RH_BOUND_RULES[proof['rule']](proof)
        if not isinstance(e, dict) or set(e) != {
                'function', 'C', 'alpha', 'degree'}:
            return None
        if e['function'] != RH_FUNCTION:
            return None
        C, a, d = rh_q(e['C']), rh_q(e['alpha']), e['degree']
        if C <= 0 or a < 0 or type(d) is not int or not 0 <= d <= 64:
            return None
        return {'function': RH_FUNCTION, 'C': str(C),
                'alpha': str(a), 'degree': d}
    except RH_ERRORS:
        return None


def rh_mellin_tail(proof, sigma, J=0, derivative=0):
    # Uniform bound on the integral from 2^J to infinity of
    # |G(x) x^(-s-1) log(x)^derivative| for Re(s)>=sigma.
    e = rh_verify_bound(proof)
    if e is None:
        raise ValueError('unverified infinite envelope')
    sigma = rh_q(sigma)
    delta = sigma - rh_q(e['alpha'])
    if delta <= 0:
        raise ValueError('sigma must exceed the envelope exponent')
    if type(J) is not int or not 0 <= J <= 10000:
        raise ValueError('J out of range')
    if type(derivative) is not int or not 0 <= derivative <= 64:
        raise ValueError('derivative out of range')
    r = 1 / (1 + delta/2)
    m = e['degree'] + derivative
    B = (rh_q(e['C']) * (J+1)**m * r**J
         * rh_factorial(m) / (1-r)**(m+1))
    return {'sigma': str(sigma), 'start_block': J,
            'derivative': derivative, 'ratio_bound': str(r),
            'absolute_tail_upper': str(B)}


def rh_analysis(proof):
    e = rh_verify_bound(proof)
    if e is None:
        return None
    a = rh_q(e['alpha'])
    checks = rh_algebra_checks()
    if not all(checks[k] is True for k in (
            'ramp_kernel', 'ode_pole_cancellation',
            'theta_polar_reflection')):
        raise ArithmeticError('symbolic analysis check failed')
    # Trusted analytic inference rules (see mathematical derivation):
    # 1. Dyadic domination => holomorphic Mellin transform Re(s)>a.
    # 2. Euler product and termwise Mellin integration give the
    #    centered ramp identity for Re(s)>max(1,a).
    # 3. Z=(s-1)*zeta(s) is holomorphic on Re(s)>0; identity theorem
    #    extends Z'+[s(s-1)M+1-(1+gamma)s]Z=0 to Re(s)>a.
    # 4. A nonzero holomorphic solution of Z'+A*Z=0 cannot have a
    #    zero in that connected domain (order-of-vanishing argument).
    # 5. The completed zeta functional equation reflects zeros
    #    within the open critical strip across Re(s)=1/2.
    return {'envelope': e, 'algebra': checks,
            'mellin_holomorphic_Re_gt': str(a),
            'zeta_zero_free_in_strip_Re_gt': str(a),
            'zeta_zero_free_in_strip_Re_lt': str(1-a),
            'foundation': 'trusted classical analytic lemmas',
            'prize_verdict': 'PROVED' if a <= RQ(1,2) else 'UNRESOLVED'}


def rh_global_verify(proof, expected):
    try:
        if expected != RH_TARGET:
            return False
        if not isinstance(proof, dict) or set(proof) != {'bound'}:
            return False
        r = rh_analysis(proof['bound'])
        return r is not None and r['prize_verdict'] == 'PROVED'
    except RH_ERRORS:
        return False


# Integrate with the previous 11.1 global-resolution registry, if present.
# The route is active but no current bound checker can resolve RH.
if 'GI_GLOBAL_CHECKERS' in globals() and 'GI_PRIZE_ROUTES' in globals():
    GI_GLOBAL_CHECKERS['rh_mellin_native'] = rh_global_verify
    GI_PRIZE_ROUTES[RH_ROUTE] = {
        'track': 'rh', 'resolution': 'PROVED',
        'statement': 'All nontrivial zeta zeros have real part 1/2.',
        'checker': 'rh_mellin_native', 'target': RH_TARGET}


def rh_analysis_selftest():
    p = {'rule': 'elementary-v1'}
    r = rh_analysis(p)
    if r is None or r['prize_verdict'] != 'UNRESOLVED':
        raise RuntimeError('elementary bound incorrectly promoted')
    if rh_verify_bound({'rule': 'elementary-v1', 'alpha': '1/2'}) is not None:
        raise RuntimeError('forged exponent accepted')
    if rh_global_verify({'bound': p}, RH_TARGET):
        raise RuntimeError('false RH certificate accepted')
    if rh_verify_bound({'rule': 'unknown'}) is not None:
        raise RuntimeError('unknown rule accepted')
    for k in range(9):
        rh_mellin_power_log('1/2', k)
    try:
        rh_mellin_tail(p, '1/2')
    except ValueError:
        pass
    else:
        raise RuntimeError('tail outside convergence region accepted')
    r['tail_examples'] = [rh_mellin_tail(p, '2', j, d)
                          for j in (0, 32, 64) for d in (0, 1)]
    return r


# Preserve every existing command-line operation.
if 'main' in globals():
    _rh_previous_main = main

    def main():
        import sys, json
        if sys.argv[1:] == ['--rh-analysis']:
            print(json.dumps(rh_analysis_selftest(), indent=2))
            return 0
        return _rh_previous_main()
# ============================================================
# END AGENT GI 11.2 EXTENSION
# ============================================================

# ============================================================
# AGENT GI 12.0: CONTINUOUS RESEARCH CONTROLLER
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Insert immediately before the existing final __main__ guard.
# Standard library only. Run one process per research directory.
# ============================================================
import os as gi12_os
import sys as gi12_sys
import time as gi12_time


def gi12_write(path, value):
    tmp = path.with_suffix('.tmp')
    with tmp.open('w', encoding='utf-8') as f:
        json.dump(value, f, indent=2, allow_nan=False)
        f.flush()
        gi12_os.fsync(f.fileno())
    gi12_os.replace(tmp, path)


def gi12_read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def gi12_math_job(job):
    # Ignore only computational resource budgets, not assumptions,
    # domains, certificate languages, or theorem statements.
    return {k:v for k,v in job.items()
            if not (k == 'budget' and job['kind'] in ('logic','sat'))}


def gi12_budget(stage):
    return {'max_weight': 2+stage, 'steps': 500+500*stage,
            'max_size': 2+stage//3, 'max_models': 256+512*stage,
            'term_limit': 1000+1000*stage}


def gi12_round(config, stage):
    if config['mode'] == 'job':
        j = dict(config['job'])
        if j['kind'] == 'infinite_chain':
            j['budget'] = gi12_budget(stage)
            if 'plan' in j:
                yield {'role':'chain','job':j}
            else:
                yield {'role':'chain','job':{**j,'plan':[{'rule':'logic','goal':j['goal']}]}}
                if j['foundation']=='NAT':
                    yield {'role':'chain','job':{**j,'plan':[{'rule':'induction','goal':j['goal']}]}}
            return
        if j['kind'] == 'logic':
            j['budget'] = gi12_budget(stage)
        elif j['kind'] == 'sat':
            j['budget'] = max(j.get('budget',0), 1000*(stage+1)**2)
        yield {'role':'target','job':j}
        if j['kind'] == 'logic':
            for g in propose(j['axioms'],j['goal']):
                if g not in j['axioms'] and g != j['goal']:
                    yield {'role':'lemma','job':{**j,'goal':g}}
            yield {'role':'compose','job':j}
            yield {'role':'repair','job':{
                'kind':'repair','axioms':j['axioms'],'goal':j['goal'],
                'max_additions':min(3,1+stage//3),'budget':j['budget']}}
        return
    tracks = config['tracks']
    N = min(100000, 16*(stage+1)**2)
    for t in tracks:
        yield {'role':'track','job':{'kind':'millennium','track':t,
                                     **({'N':N} if t=='rh' else {})}}
    if 'rh' in tracks:
        yield {'role':'experiment','job':{'kind':'centered','N':N,'steps':8}}
        yield {'role':'experiment','job':{'kind':'centered_extremum','N':N}}
        # Discover sharp fourth-power sampling constants on n >= a.
        # c*n^3 - ((n+1)^4-n^4) >= 0.
        a = stage+1
        c = F(4)+F(6,a)+F(4,a*a)+F(1,a**3)
        for b in (c,c-F(1,a**3)):
            yield {'role':'auxiliary','job':{'kind':'real',
                'coefficients':['-1','-4','-6',str(b-4)],
                'domain':{'kind':'ray','lower':str(a)}}}


def gi12_report_ok(r, job):
    return verify_report(r,job) and r['evidence'] is not None


def gi12_known_lemmas(root, job):
    # Replay every imported lemma before using it. Never add a repair
    # assumption or a countermodel to the theorem's premises.
    seen = set(job['axioms']) | {job['goal']}
    for p in sorted((root/'records').glob('*.json')):
        row = gi12_read(p)
        if row.get('role') != 'lemma':
            continue
        r = row.get('result') or {}
        j = r.get('claim',{})
        if (j.get('kind') == 'logic' and j.get('axioms') == job['axioms']
                and j.get('goal') not in seen and r.get('verdict') == 'PROVED'
                and gi12_report_ok(r,j)):
            seen.add(j['goal'])
            yield j['goal']


def gi12_compose(root, job):
    if 'gi_build_chain' not in globals():
        return None
    lemmas = list(gi12_known_lemmas(root,job))
    if not lemmas:
        return None
    target = {'foundation':'FOL','axioms':job['axioms'],'goal':job['goal']}
    plan = [{'rule':'logic','goal':g} for g in lemmas+[job['goal']]]
    cert = gi_build_chain({**target,'plan':plan,'budget':job['budget']})
    if cert is not None and not gi_verify_chain(cert,target):
        raise RuntimeError('composed proof rejected')
    return cert


# Additional source-defined discovery generators may be appended here.
# Their outputs are untrusted jobs and must pass the native verifier.
GI12_DISCOVERERS = [gi12_round]


def gi12_global_proposals(config, stage):
    if config['mode']=='prize' and 'rh' in config['tracks']:
        if 'RH_ROUTE' in globals() and 'GI_RH_BOUND_RULES' in globals():
            for rule in GI_RH_BOUND_RULES:
                yield 'rh', {'kind':'gi_global_proof','route':RH_ROUTE,
                             'proof':{'bound':{'rule':rule}}}


# Extend with source-defined generators of complete candidate proofs.
GI12_GLOBAL_PROPOSERS = [gi12_global_proposals]


def gi12_global(track, certificate):
    # No new trusted verifier is loaded from a research file.
    if 'gi_verify_global' not in globals():
        return None
    v = gi_verify_global(track,certificate)
    if v not in ('PROVED','DISPROVED'):
        return None
    ledger = {'version':'10.0','tracks':{
        track:track_report(track,[certificate])}}
    if not verify_ledger(ledger):
        raise RuntimeError('global ledger rejected')
    return ledger


def gi12_resolution(config, row):
    # Only the exact requested target may terminate the controller.
    role, r = row['role'],row.get('result')
    if r is None:
        return {}
    if config['mode'] == 'job':
        j = config['job']
        if role == 'chain' and j['kind'] == 'infinite_chain':
            if gi_verify_chain(r,{k:j[k] for k in ('foundation','axioms','goal')}):
                return {'target':'PROVED'}
        if role == 'compose' and j['kind'] == 'logic':
            target = {'foundation':'FOL','axioms':j['axioms'],'goal':j['goal']}
            if gi_verify_chain(r,target):
                return {'target':'PROVED'}
        if role in ('target','submitted-job'):
            claim = r['claim']
            if (gi12_math_job(claim) == gi12_math_job(j)
                    and gi12_report_ok(r,claim)
                    and r['verdict'] != 'SCOPED_RESEARCH'):
                return {'target':r['verdict']}
        return {}
    if role == 'global':
        t = row['track']
        if t in config['tracks']:
            ledger = gi12_global(t,r)
            if ledger:
                return {t:ledger['tracks'][t]['prize_verdict']}
    if role == 'track':
        j = r['claim']
        if j['kind']=='millennium' and gi12_report_ok(r,j):
            t = j['track']
            if t in config['tracks']:
                v = r['evidence']['tracks'][t]['prize_verdict']
                if v == 'RH_REFUTED_VIA_LAGARIAS' and t == 'rh':
                    return {t:'DISPROVED'}
    return {}


def gi12_research(config, directory, rounds=0, delay=1.0):
    root = Path(directory)
    root.mkdir(parents=True,exist_ok=True)
    for folder in ('records','inbox','rejected'):
        (root/folder).mkdir(exist_ok=True)
    state_path = root/'state.json'
    if state_path.exists():
        state = gi12_read(state_path)
        if state['config'] != config:
            raise ValueError('different target: use a new research directory')
    else:
        state = {'config':config,'next_round':0}
        gi12_write(state_path,state)
    wanted = set(config['tracks']) if config['mode']=='prize' else {'target'}
    resolved = {}
    def absorb(row):
        for t,v in gi12_resolution(config,row).items():
            if t in resolved and resolved[t] != v:
                raise RuntimeError('conflicting verified conclusions')
            resolved[t] = v
    # Resume only after replaying stored termination evidence.
    for p in sorted((root/'records').glob('*.json')):
        row = gi12_read(p)
        if row['role'] in ('global','track','target','compose','submitted-job','chain'):
            absorb(row)
    attempted_inbox = set()
    completed = 0
    try:
        while not wanted <= resolved.keys():
            if (root/'STOP').exists() or (rounds and completed >= rounds):
                break
            stage = state['next_round']
            # Inbox accepts data, never executable source or new axioms
            # promoted to trusted foundations. Submit complete JSON files.
            for p in sorted((root/'inbox').glob('*.json')):
                try:
                    item = gi12_read(p)
                    key = digest(item)
                    if key in attempted_inbox:
                        continue
                    attempted_inbox.add(key)
                    if set(item)=={'track','certificate'}:
                        t,c = item['track'],item['certificate']
                        if config['mode']!='prize' or t not in wanted or not gi12_global(t,c):
                            raise ValueError('unverified global certificate')
                        row = {'role':'global','track':t,'result':c}
                    elif set(item)=={'chain'}:
                        if 'gi_verify_chain' not in globals() or not gi_verify_chain(item['chain']):
                            raise ValueError('invalid chain')
                        row = {'role':'chain','result':item['chain']}
                    elif set(item)=={'job'}:
                        j = item['job']
                        r = solve_job(j)
                        if not verify_report(r,j):
                            raise ValueError('submitted job replay failed')
                        row = {'role':'submitted-job','result':r}
                    else:
                        raise ValueError('unknown submission format')
                except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,RuntimeError,OSError,RecursionError) as e:
                    gi12_write(root/'rejected'/p.name,{'error':str(e)})
                    continue
                gi12_write(root/'records'/('inbox-'+key+'.json'),row)
                absorb(row)
            # Try global resolution candidates generated by the research
            # strategies, even when every finite test has already passed.
            for generator in GI12_GLOBAL_PROPOSERS:
                for t,c in generator(config,stage):
                    if t not in wanted or config['mode']!='prize':
                        continue
                    ledger = gi12_global(t,c)
                    if ledger is not None:
                        row = {'role':'global','track':t,'result':c}
                        gi12_write(root/'records'/('global-'+digest(c)+'.json'),row)
                        absorb(row)
                    else:
                        gi12_write(root/'rejected'/('global-'+digest(c)+'.json'),
                                   {'track':t,'candidate':c,'error':'global proof not established'})
            for generator in GI12_DISCOVERERS:
                for task in generator(config,stage):
                    if wanted <= resolved.keys() or (root/'STOP').exists():
                        break
                    role,j = task['role'],task['job']
                    # Composition depends on accumulated knowledge, so
                    # allow a fresh composition attempt each round.
                    key = digest([task,stage if role=='compose' else None])
                    path = root/'records'/(key+'.json')
                    if path.exists():
                        continue
                    # Skip previously resolved exact lemma statements,
                    # even when the next search budget is larger.
                    if role=='lemma' and gi12_lemma_done(root,j):
                        continue
                    try:
                        if role=='compose':
                            r = gi12_compose(root,j)
                        elif role=='chain':
                            r = gi_build_chain(j)
                            if r is not None and not gi_verify_chain(r,j):
                                raise RuntimeError('chain replay failed')
                        else:
                            r = solve_job(j)
                        if role not in ('compose','chain') and not verify_report(r,j):
                            raise RuntimeError('native replay failed')
                        row = {'role':role,'result':r}
                    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,RuntimeError,RecursionError) as e:
                        row = {'role':role,'result':None,'error':str(e)}
                    gi12_write(path,row)
                    absorb(row)
                    print('ROUND',stage,'ROLE',role,'KIND',j['kind'],
                          'VERDICT',r.get('verdict','CHAIN') if row['result'] is not None else 'NO_CERTIFICATE',flush=True)
            if (root/'STOP').exists() or wanted <= resolved.keys():
                break
            state['next_round'] = stage+1
            gi12_write(state_path,state)
            completed += 1
            gi12_time.sleep(delay)
    except KeyboardInterrupt:
        print('\nResearch paused. Restart to resume.',flush=True)
    summary = {'resolved':resolved,'remaining':sorted(wanted-resolved.keys()),
               'next_round':state['next_round']}
    gi12_write(root/'summary.json',summary)
    print(json.dumps(summary,indent=2),flush=True)
    return 0


def gi12_lemma_done(root,job):
    for p in (root/'records').glob('*.json'):
        row = gi12_read(p)
        if row.get('role')!='lemma' or row.get('result') is None:
            continue
        r = row['result']; j = r['claim']
        if (gi12_math_job(j)==gi12_math_job(job) and gi12_report_ok(r,j)
                and r['verdict'] in ('PROVED','DISPROVED')):
            return True
    return False


_gi12_previous_main = main

def main():
    flags = ('--research','--research-job')
    if not any(a in flags or any(a.startswith(f+'=') for f in flags)
               for a in gi12_sys.argv[1:]):
        return _gi12_previous_main()
    p = argparse.ArgumentParser(description='Agent GI 12 continuous research')
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--research',choices=['all',*TRACKS])
    g.add_argument('--research-job')
    p.add_argument('--research-dir',default='gi12_research')
    p.add_argument('--research-rounds',type=int,default=0)
    p.add_argument('--research-delay',type=float,default=1.0)
    a = p.parse_args()
    if a.research_rounds<0 or not 0<=a.research_delay<=3600:
        p.error('invalid research limits')
    if a.research_job:
        j = gi12_read(Path(a.research_job))
        if j['kind'] not in set(SCOPES)|{'infinite_chain'} or j['kind']=='millennium':
            p.error('use --research for a Millennium track')
        if j['kind']=='infinite_chain' and 'gi_build_chain' not in globals():
            p.error('infinite_chain requires Agent GI 11.1')
        config = {'mode':'job','job':j}
    else:
        config = {'mode':'prize','tracks':list(TRACKS) if a.research=='all' else [a.research]}
    return gi12_research(config,a.research_dir,a.research_rounds,a.research_delay)
# ============================================================
# END AGENT GI 12.0 CONTINUOUS RESEARCH CONTROLLER
# ============================================================

# ============================================================
# AGENT GI 12.1: RECURSIVE STRATEGY DISCOVERY
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Insert above the final __main__ guard of Agent GI 12.0.
# Standard library only. Finite arithmetic is never a global proof.
# ============================================================

GI121_KIND = 'rh_dilation_filter'
SCOPES[GI121_KIND] = ('Finite integer recurrence inequality for U(m)=G(m)-2, '
                       'where G is the centered von Mangoldt ramp; no global RH conclusion.')
GI121_ROOT = None


def gi121_weight(m, q):
    # q^j <= sqrt(m) < q^(j+1), where q^(2j) <= m < q^(2j+2).
    w = 1
    while m >= q*q:
        m //= q*q
        w *= q
    return w


def gi121_parameters(j):
    if set(j) != {'kind','q','coefficients','sign','N','C'} or j['kind'] != GI121_KIND:
        raise ValueError('invalid filter job')
    q, N, sign = j['q'], j['N'], j['sign']
    if type(q) is not int or not 2 <= q <= 8:
        raise ValueError('q must be 2..8')
    if type(sign) is not int or sign not in (-1,1):
        raise ValueError('sign must be +1 or -1')
    if not isinstance(j['coefficients'],list) or not 1 <= len(j['coefficients']) <= 4:
        raise ValueError('one to four filter coefficients required')
    a = tuple(map(Q,j['coefficients'])); C = Q(j['C'])
    r = sum((v/q**i for i,v in enumerate(a,1)),F(0))
    start = q**(2*len(a))
    if any(v < 0 for v in a) or not 0 <= r < 1 or C < 0:
        raise ValueError('require nonnegative coefficients, C>=0 and contraction mass <1')
    if type(N) is not int or not start <= N <= 100000:
        raise ValueError('empty interval or arithmetic budget exceeded')
    return q,a,sign,N,C,r,start


def gi121_measure(j):
    # For m>=q^(2k), enclose the signed residual divided by w(m):
    # sign*[U(m)-sum_i a_i U(floor(m/q^(2i)))]/w(m), U=G-2.
    q,a,sign,N,C,r,start = gi121_parameters(j)
    B = centered_bounds_cached(N)
    def signed(m):
        l,u = B[m-1]; l -= 2; u -= 2
        return (l,u) if sign==1 else (-u,-l)
    base_upper = max([F(0)] + [signed(m)[1]/gi121_weight(m,q)
                               for m in range(1,start)])
    lower = upper = witness = None
    for m in range(start,N+1):
        l,u = signed(m)
        for i,v in enumerate(a,1):
            x,y = signed(m//q**(2*i))
            l -= v*y; u -= v*x
        w = gi121_weight(m,q); l /= w; u /= w
        if lower is None or l > lower: lower,witness = l,m
        if upper is None or u > upper: upper = u
    return {'lower':str(lower),'upper':str(upper),'witness':witness,
            'base_upper':str(base_upper),'contraction_mass':str(r),
            'conditional_K':str(max(base_upper,C/(1-r))),
            'start':start,'end':N}


def gi121_verdict(j,c):
    # Conditional induction (NOT a global certificate): if this recurrence
    # holds for all integers m>=start, then sign*U(m)<=K*w(m), with
    # K=max(base_upper,C/(1-r)). The same argument on the finite interval
    # is valid, since all parent indices are smaller than m.
    # Recompute all exact enclosures rather than trusting supplied numbers.
    if c != gi121_measure(j): return None
    C = Q(j['C'])
    if Q(c['lower']) > C: return 'DISPROVED'
    if Q(c['upper']) <= C: return 'PROVED_ON_INTERVAL'
    return 'UNRESOLVED'


_gi121_old_evidence = evidence_verdict
_gi121_old_solve = solve_job


def evidence_verdict(j,c):
    if j['kind'] == GI121_KIND: return gi121_verdict(j,c)
    return _gi121_old_evidence(j,c)


def solve_job(j):
    if j['kind'] != GI121_KIND: return _gi121_old_solve(j)
    c = gi121_measure(j); v = gi121_verdict(j,c)
    r = {'schema':'agent-gi11-v1','claim':j,'scope':SCOPES[GI121_KIND],
         'verdict':v,'evidence':c}
    return {**r,'sha256':digest(r)}


def gi121_job(q,a,sign,N,C=0):
    return {'kind':GI121_KIND,'q':q,'coefficients':list(map(str,a)),
            'sign':sign,'N':N,'C':str(C)}


def gi121_history(root,q,sign):
    # Include successful and failed candidates. Reverify before reuse.
    if root is None: return
    for p in sorted((root/'records').glob('*.json')):
        row = gi12_read(p)
        if row.get('role') != 'strategy': continue
        r = row.get('result') or {}; j = r.get('claim',{})
        if (j.get('kind') == GI121_KIND and j.get('q') == q
                and j.get('sign') == sign and verify_report(r,j)
                and r['evidence'] is not None):
            yield r


def gi121_mutations(a,step,q,training):
    # Recursive mutations: change a coefficient, add a lag, delete a lag.
    yield a
    for i in range(len(a)):
        for d in (-step,step):
            b = list(a); b[i] += d; yield tuple(b)
    if len(a) < 4 and q**(2*(len(a)+1)) <= training:
        yield a+(step,)
    if len(a) > 1: yield a[:-1]


def gi121_filter_search(root,stage,q,sign,N):
    training = N//2
    if training < q*q: return
    past = list(gi121_history(root,q,sign))
    def score(r):
        e = r['evidence']
        t = max(F(0),Q(e['upper']))/(1-Q(e['contraction_mass']))
        return max(Q(e['base_upper']),t),t
    # Compare previous candidates at the largest available common horizon.
    H = max((r['claim']['N'] for r in past),default=0)
    parents = sorted((r for r in past if r['claim']['N']==H),key=score)[:2]
    seeds = [(F(0),),(F(q,2),)]
    seeds += [tuple(map(Q,r['claim']['coefficients'])) for r in parents]
    step = F(1,2**min(8,1+stage//6))
    candidates = set()
    for a in seeds:
        candidates.update(gi121_mutations(a,step,q,training))
    ranked = []
    for a in sorted(candidates):
        j = gi121_job(q,a,sign,training)
        try: gi121_parameters(j)
        except ValueError: continue
        e = gi121_measure(j)
        C = max(F(0),Q(e['upper']))
        cost = C/(1-Q(e['contraction_mass']))
        ranked.append((max(Q(e['base_upper']),cost),cost,a,C))
    if not ranked: return
    # Train on the prefix, then challenge on the entire larger interval.
    _,_,a,C = min(ranked)
    # Test the selected bound, a stricter version, and repair using the
    # measured upper endpoint. Finite repair is not universal induction.
    challenge = gi121_job(q,a,sign,N,C)
    yield challenge
    if C > 0: yield gi121_job(q,a,sign,N,C/2)
    repaired = max(F(0),Q(gi121_measure(challenge)['upper']))
    if repaired > C: yield gi121_job(q,a,sign,N,repaired)


def gi121_subgoals(f):
    # Decompose conjunctions/equivalences, including under universal
    # quantifiers and implication consequents. Preserve all binders.
    if not isinstance(f,tuple): return []
    op = f[0]
    if op == 'and':
        return [f[1],f[2]] + gi121_subgoals(f[1])+gi121_subgoals(f[2])
    if op == 'iff':
        return [('implies',f[1],f[2]),('implies',f[2],f[1])]
    if op == 'forall':
        return [('forall',f[1],g) for g in gi121_subgoals(f[2])]
    if op == 'implies':
        return [('implies',f[1],g) for g in gi121_subgoals(f[2])]
    return []


def gi121_discover(config,stage):
    if config['mode']=='job' and config['job']['kind']=='logic':
        j = config['job']; base = parse(j['goal']); seen = {base}
        for g in gi121_subgoals(base):
            if g in seen: continue
            seen.add(g); text = show(g)
            problem(j['axioms'],text)
            yield {'role':'lemma','job':{**j,'goal':text,'budget':gi12_budget(stage)}}
        return
    if config['mode']!='prize' or 'rh' not in config['tracks']: return
    q = 2+stage%3
    N = min(100000,max(64,16*(stage+2)**2))
    for sign in (1,-1):
        for j in gi121_filter_search(GI121_ROOT,stage,q,sign,N):
            yield {'role':'strategy','job':j}


GI12_DISCOVERERS.append(gi121_discover)
_gi121_old_research = gi12_research


def gi12_research(config,directory,rounds=0,delay=1.0):
    global GI121_ROOT
    old = GI121_ROOT; GI121_ROOT = Path(directory)
    try: return _gi121_old_research(config,directory,rounds,delay)
    finally: GI121_ROOT = old


# An unresolved report can contain useful evidence. It must not stop a
# target investigation just because that evidence replays successfully.
_gi121_old_resolution = gi12_resolution


def gi12_resolution(config,row):
    r = row.get('result')
    if isinstance(r,dict) and r.get('verdict')=='UNRESOLVED': return {}
    return _gi121_old_resolution(config,row)


def gi121_selftest():
    import copy
    # Exact weight identity required by the conditional induction rule.
    for q in range(2,9):
        for m in range(q*q,500):
            assert gi121_weight(m,q)==q*gi121_weight(m//(q*q),q)
    j = gi121_job(2,[F(1,2)],1,64,100)
    r = solve_job(j)
    assert r['verdict']=='PROVED_ON_INTERVAL' and verify_report(r,j)
    bad = copy.deepcopy(r); bad['evidence']['upper']='-100'
    bad['sha256']=digest({k:v for k,v in bad.items() if k!='sha256'})
    assert not verify_report(bad,j)
    try: solve_job(gi121_job(2,[2],1,64))
    except ValueError: pass
    else: raise RuntimeError('noncontractive filter accepted')
    low = solve_job(gi121_job(2,[0],-1,64,0))
    assert low['verdict']=='DISPROVED' and verify_report(low)
    e = low['evidence']; mid = (Q(e['lower'])+Q(e['upper']))/2
    u = gi121_job(2,[0],-1,64,mid); ur = solve_job(u)
    assert ur['verdict']=='UNRESOLVED' and verify_report(ur,u)
    assert gi12_resolution({'mode':'job','job':u},{'role':'target','result':ur})=={}
    s = list(gi121_filter_search(None,0,2,1,64))
    assert s and all(verify_report(solve_job(x),x) for x in s)
    g = '(forall ?x (implies (P ?x) (and (Q ?x) (R ?x))))'
    children = list(gi121_subgoals(parse(g)))
    assert len(children)==2
    for c in children: problem([],show(c))
    # A finite report is not a global RH certificate.
    assert gi_verify_global('rh',r) is None
    return {'weight_identity':'PASS','finite_replay':'PASS',
            'forgery_rejection':'PASS','noncontractive_rejection':'PASS',
            'counterexample':'PASS','strategy_search':'PASS',
            'logical_decomposition':'PASS','unresolved_does_not_stop':'PASS',
            'false_global_promotion':'REJECTED'}


_gi121_old_main = main


def main():
    if gi12_sys.argv[1:] == ['--strategy-test']:
        print(json.dumps(gi121_selftest(),indent=2)); return 0
    return _gi121_old_main()

# END AGENT GI 12.1

# ============================================================
# AGENT GI 13.0: CERTIFIED POLYNOMIAL ABSTRACTION
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Insert before the final __main__ guard of Agent GI 12.1.
# Learned definitions are data, never new trusted axioms.
# ============================================================

GI13_KIND = 'polynomial_abstraction'
GI13_DEGREE = 64
GI13_DEPTH = 8
GI13_MEMORY = 128
SCOPES[GI13_KIND] = (
    'Rational univariate polynomial nonnegativity on the specified '
    'real domain, by exact composition and certified range inclusion.'
)


def gi13_outer(p, h):
    # Find A such that p=A(h), or reject. Exact leading-term elimination.
    if len(h) < 3 or h[-1] != 1 or h[0] != 0:
        return None
    d = len(h)-1
    r = p
    a = [F(0)]*(max(0, len(p)-1)//d+1)
    while r:
        k, rem = divmod(len(r)-1, d)
        if rem:
            return None
        a[k] += r[-1]
        r = pa(r, ps(pw(h,k), -r[-1]))
    a = pt(a)
    return a if pcompose(a,h)==p else None


def gi13_discover_maps(p):
    # For p=A(h), normalize h monic with constant zero.
    # The top d-1 coefficients of p determine those of h,
    # because lower powers of h have degree at most deg(p)-d.
    n = len(p)-1
    for d in range(2,n//2+1):
        if n%d:
            continue
        k = n//d
        h = [F(0)]*d+[F(1)]
        for i in range(1,d):
            hp = pw(pt(h),k)
            h[d-i] = (p[n-i]/p[-1]-hp[n-i])/k
        h = pt(h)
        a = gi13_outer(p,h)
        if a is not None and 2 <= len(a)-1 < n:
            yield h


def gi13_nonnegative(p,dom,c):
    return (isinstance(c,dict) and c.get('mode') in ('zero','nonnegative')
            and pt(c['coefficients'])==p and c['domain']==dom
            and verify_real(c))


def gi13_range_polys(h,target):
    # Derive the exact inequalities needed to prove h(x) in target.
    domain_transform(h,target)
    if target['kind']=='real':
        return []
    lo = Q(target['lower'])
    out = [pa(h,(-lo,))]
    if target['kind']=='interval':
        out.append(pa((Q(target['upper']),),ps(h,-1)))
    return out


def gi13_verify_tree(p,dom,c,depth=0):
    # Trusted composition rule: h(D) subset E, A>=0 on E,
    # and p=A(h) imply p>=0 on D.
    try:
        if depth > GI13_DEPTH or len(p)-1 > GI13_DEGREE:
            return False
        domain_transform(p,dom)
        if c['rule']=='leaf':
            return (set(c)=={'rule','proof'} and
                    gi13_nonnegative(p,dom,c['proof']))
        if c['rule']!='compose' or set(c)!={
            'rule','inner','outer','image','range_proofs','outer_proof'
        }:
            return False
        h,a = pt(c['inner']),pt(c['outer'])
        if not (2<=len(h)-1<len(p)-1 and 2<=len(a)-1<len(p)-1):
            return False
        if pcompose(a,h)!=p:
            return False
        image = c['image']
        needed = gi13_range_polys(h,image)
        proofs = c['range_proofs']
        return (len(needed)==len(proofs) and
                all(gi13_nonnegative(q,dom,r) for q,r in zip(needed,proofs)) and
                gi13_verify_tree(a,image,c['outer_proof'],depth+1))
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,
            AttributeError,RecursionError):
        return False


def gi13_build(p,dom,learned=(),depth=0,discover=True):
    if depth>GI13_DEPTH or len(p)-1>GI13_DEGREE:
        return None
    domain_transform(p,dom)
    if depth<GI13_DEPTH:
        maps = list(learned)[:GI13_MEMORY]
        if discover:
            maps += sorted(gi13_discover_maps(p),key=len,reverse=True)
        for h in dict.fromkeys(maps):
            a = gi13_outer(p,h)
            if a is None or not (2<=len(a)-1<len(p)-1):
                continue
            # Candidate image domains are hypotheses, not axioms.
            images = [{'kind':'ray','lower':'0'}, {'kind':'real'}]
            if dom['kind']=='interval':
                images.insert(0,{'kind':'interval','lower':'0','upper':'1'})
            for image in images:
                needed = gi13_range_polys(h,image)
                proofs = [real_certificate(plist(q),dom) for q in needed]
                if not all(gi13_nonnegative(q,dom,r) for q,r in zip(needed,proofs)):
                    continue
                child = gi13_build(a,image,learned,depth+1,discover)
                if child is not None:
                    c = {'rule':'compose','inner':plist(h),'outer':plist(a),
                         'image':image,'range_proofs':proofs,'outer_proof':child}
                    if gi13_verify_tree(p,dom,c,depth):
                        return c
    r = real_certificate(plist(p),dom)
    if gi13_nonnegative(p,dom,r):
        return {'rule':'leaf','proof':r}
    return None


def gi13_maps(c):
    if c.get('rule')=='compose':
        yield pt(c['inner'])
        yield from gi13_maps(c['outer_proof'])


def gi13_load_memory(root):
    # Replay old reports before extracting definitions. Even learned
    # definitions receive fresh range and identity checks in new contexts.
    out = {}
    if root is not None:
        for path in sorted(Path(root).glob('*.json')):
            try:
                r = gi12_read(path)
                if 'role' in r:
                    r = r.get('result') or {}
                if r['claim']['kind']!=GI13_KIND or r['verdict']!='PROVED' or not verify_report(r):
                    continue
                for h in gi13_maps(r['evidence']):
                    out[h]=None
                    if len(out)>=GI13_MEMORY:
                        return tuple(out)
            except (OSError,ValueError,TypeError,KeyError,AttributeError):
                continue
    return tuple(out)


_gi13_previous_evidence = evidence_verdict
_gi13_previous_solve = solve_job


def evidence_verdict(j,c):
    if j['kind']!=GI13_KIND:
        return _gi13_previous_evidence(j,c)
    p,dom = pt(j['coefficients']),j['domain']
    if len(p)-1>GI13_DEGREE:
        return None
    if c.get('rule')=='negative':
        r=c['proof']
        if (set(c)=={'rule','proof'} and r['mode']=='negative' and
            pt(r['coefficients'])==p and r['domain']==dom and verify_real(r)):
            return 'DISPROVED'
        return None
    return 'PROVED' if gi13_verify_tree(p,dom,c) else None


def gi13_solve(j,learned=(),discover=True):
    if set(j)!={'kind','coefficients','domain'} or j['kind']!=GI13_KIND:
        raise ValueError('invalid abstraction job')
    p,dom = pt(j['coefficients']),j['domain']
    if len(p)-1>GI13_DEGREE:
        raise ValueError('abstraction degree budget exceeded')
    c=gi13_build(p,dom,learned,discover=discover)
    if c is None:
        r=real_certificate(plist(p),dom)
        if r is not None and r['mode']=='negative':
            c={'rule':'negative','proof':r}
    v='UNRESOLVED' if c is None else evidence_verdict(j,c)
    if v is None:
        raise RuntimeError('abstraction rejected by verifier')
    r={'schema':'agent-gi11-v1','claim':j,'scope':SCOPES[GI13_KIND],
       'verdict':v,'evidence':c}
    return {**r,'sha256':digest(r)}


def solve_job(j):
    if j['kind']!=GI13_KIND:
        return _gi13_previous_solve(j)
    root = globals().get('GI121_ROOT')
    return gi13_solve(j,gi13_load_memory(root/'records' if root is not None else None))


def gi13_selftest():
    import copy, tempfile
    dom={'kind':'real'}
    h=pt([0,0,1,-2,1])  # (x^2-x)^2
    def job(p):
        return {'kind':GI13_KIND,'coefficients':plist(p),'domain':dom}
    j=job(pcompose(pt([0,1,0,1]),h))
    r=solve_job(j)
    assert r['verdict']=='PROVED' and verify_report(r,j)
    assert r['evidence']['rule']=='compose'
    assert h in tuple(gi13_maps(r['evidence']))
    with tempfile.TemporaryDirectory() as root:
        gi12_write(Path(root)/'first.json',r)
        learned=gi13_load_memory(root)
        # Disable fresh decomposition to establish actual reuse.
        j2=job(pcompose(pt([1,1,0,0,0,1]),h))
        r2=gi13_solve(j2,learned,discover=False)
        assert verify_report(r2,j2) and r2['evidence']['rule']=='compose'
        assert pt(r2['evidence']['inner'])==h
        assert gi13_solve(j2,(),discover=False)['evidence']['rule']=='leaf'
        for key,value in [('inner',['0','1','1']),('image',{'kind':'real'}),
                          ('range_proofs',[])]:
            bad=copy.deepcopy(r2); bad['evidence'][key]=value
            bad['sha256']=digest({k:v for k,v in bad.items() if k!='sha256'})
            assert not verify_report(bad,j2)
        bad=copy.deepcopy(r2); bad['evidence']['outer_proof']={'rule':'leaf','proof':real_certificate(['1'],{'kind':'ray','lower':'0'})}
        bad['sha256']=digest({k:v for k,v in bad.items() if k!='sha256'})
        assert not verify_report(bad,j2)
    neg=solve_job(job(pt([-1,0,1])))
    assert neg['verdict']=='DISPROVED' and verify_report(neg)
    return {'discovered_map':plist(h),'first_degree':len(pt(j['coefficients']))-1,
            'second_degree':len(pt(j2['coefficients']))-1,
            'learned_map_reused_without_discovery':True,
            'identity_range_and_child_attacks_rejected':4,
            'negative_witness_replayed':True,'RH':'UNRESOLVED'}


_gi13_previous_main=main


def main():
    if gi12_sys.argv[1:]==['--abstraction-test']:
        print(json.dumps(gi13_selftest(),indent=2)); return 0
    if gi12_sys.argv[1:2]==['--abstract']:
        p=argparse.ArgumentParser(description='Agent GI 13 polynomial abstraction')
        p.add_argument('--abstract',required=True)
        p.add_argument('--memory',default='gi13_language')
        p.add_argument('--out',default='gi13_proof.json')
        a=p.parse_args()
        root=Path(a.memory); root.mkdir(parents=True,exist_ok=True)
        j=gi12_read(Path(a.abstract)); r=gi13_solve(j,gi13_load_memory(root))
        if not verify_report(r,j):
            raise RuntimeError('proof replay failed')
        gi12_write(Path(a.out),r)
        gi12_write(root/(r['sha256']+'.json'),r)
        print(r['verdict']); return 0
    return _gi13_previous_main()

# END AGENT GI 13.0

if __name__=='__main__': raise SystemExit(main())
'''

# ========================================================================
# COLLATZ_ADAPTIVE_EVIDENCE.json
FILES['COLLATZ_ADAPTIVE_EVIDENCE.json'] = r"""{
  "rows": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "seed": 20261203,
        "counts": {
          "actual_starts": 2336,
          "online_identity_checks": 224256,
          "independent_suffix_checks": 18688,
          "small_endpoint_certificates": 6430,
          "formal_reset_certificates": 10,
          "variable_block_checks": 3012,
          "cycle_words": 21844,
          "positive_rational_cycles": 21393,
          "integral_cycle_words": 7,
          "strong_suffix_cycle_controls": 13354,
          "GI_verified": 3,
          "GI_tamper_rejections": 3
        },
        "reset": [
          {
            "block_length": 1,
            "total_length": 1,
            "total_valuation": 4,
            "least_start_bits": 3,
            "endpoint_bits": 1
          },
          {
            "block_length": 2,
            "total_length": 3,
            "total_valuation": 11,
            "least_start_bits": 11,
            "endpoint_bits": 5
          },
          {
            "block_length": 4,
            "total_length": 7,
            "total_valuation": 22,
            "least_start_bits": 22,
            "endpoint_bits": 11
          },
          {
            "block_length": 8,
            "total_length": 15,
            "total_valuation": 42,
            "least_start_bits": 43,
            "endpoint_bits": 24
          },
          {
            "block_length": 16,
            "total_length": 31,
            "total_valuation": 76,
            "least_start_bits": 77,
            "endpoint_bits": 51
          },
          {
            "block_length": 32,
            "total_length": 63,
            "total_valuation": 137,
            "least_start_bits": 138,
            "endpoint_bits": 101
          },
          {
            "block_length": 64,
            "total_length": 127,
            "total_valuation": 251,
            "least_start_bits": 252,
            "endpoint_bits": 202
          },
          {
            "block_length": 128,
            "total_length": 255,
            "total_valuation": 468,
            "least_start_bits": 469,
            "endpoint_bits": 405
          },
          {
            "block_length": 256,
            "total_length": 511,
            "total_valuation": 890,
            "least_start_bits": 888,
            "endpoint_bits": 808
          },
          {
            "block_length": 512,
            "total_length": 1023,
            "total_valuation": 1720,
            "least_start_bits": 1721,
            "endpoint_bits": 1623
          }
        ],
        "examples": [
          {
            "n": 3,
            "k": 2,
            "y": 1
          },
          {
            "n": 3,
            "k": 4,
            "y": 1
          },
          {
            "n": 3,
            "k": 8,
            "y": 1
          },
          {
            "n": 3,
            "k": 16,
            "y": 1
          },
          {
            "n": 3,
            "k": 32,
            "y": 1
          },
          {
            "n": 3,
            "k": 64,
            "y": 1
          },
          {
            "n": 3,
            "k": 96,
            "y": 1
          },
          {
            "n": 5,
            "k": 1,
            "y": 1
          }
        ],
        "GI": {
          "affine_equilibrium_identity": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "algebra",
              "variables": [
                "A",
                "D",
                "B",
                "x",
                "E"
              ],
              "relation": "=",
              "expression": "(- (+ (* A x) (* (- D A) E)) (+ (* D E) (* A (- x E))))"
            },
            "scope": "Specified polynomial identity or inequality over real assignments.",
            "verdict": "PROVED",
            "evidence": {
              "variables": [
                "A",
                "D",
                "B",
                "x",
                "E"
              ],
              "relation": "=",
              "expression": "(- (+ (* A x) (* (- D A) E)) (+ (* D E) (* A (- x E))))",
              "mode": "identity"
            },
            "sha256": "5469c4b1725f20ef7b03a124132cfbda734588f8104edee7af991e743c73ca0d"
          },
          "bounded_partition_without_existence": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(implies HasBoundedPartition Converges)"
              ],
              "goal": "Converges"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "DISPROVED",
            "evidence": {
              "axioms": [
                "(implies HasBoundedPartition Converges)"
              ],
              "goal": "Converges",
              "kind": "countermodel",
              "evidence": {
                "size": 1,
                "functions": {},
                "predicates": {
                  "Converges": [
                    0
                  ],
                  "HasBoundedPartition": [
                    0
                  ]
                }
              }
            },
            "sha256": "aac23d859133008a1055a69616e2d5198add5378fe50b91d4de52b1107bb22b8"
          },
          "conditional_suffix_closure": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(implies HasGoodEndpoints ReachesSmall)",
                "(implies ReachesSmall Converges)",
                "HasGoodEndpoints"
              ],
              "goal": "Converges"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "PROVED",
            "evidence": {
              "axioms": [
                "(implies HasGoodEndpoints ReachesSmall)",
                "(implies ReachesSmall Converges)",
                "HasGoodEndpoints"
              ],
              "goal": "Converges",
              "kind": "tableau",
              "evidence": [
                {
                  "index": 0,
                  "term": null,
                  "children": [
                    1,
                    2
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 1,
                  "term": null,
                  "children": [
                    3,
                    4
                  ]
                },
                {
                  "close": true
                },
                {
                  "close": true
                }
              ]
            },
            "sha256": "7f1b6d36fc67f029dfb1f1fc7a18ed7beb60cad45376cb5d34787726cf69c4b1"
          }
        },
        "source_sha256": {
          "CornfieldLabs_Collatz_Adaptive_Equilibrium.py": "43548aeb8e79850c5edab7458a37812d25e2a02ee02df077424798f5bb9f888b",
          "CornfieldLabs_Ramanujan_Protocol.py": "c7b4ab96aec44b17946a09d80f23a3cb2a4a85e7689daee8babdc1c901ee9629",
          "CornfieldLabs_Collatz_Spectral_Carry_Closure.py": "571d84fbea440bfc92ad2db942e7ab9d8d2a544d88a22c2151062188b5510029",
          "agent_gi_conjecture_generator.py": "d27a5eb1e6ce177bcdab1807fb70ca68a733eb82657d8137883db8e1187ac0ce"
        },
        "proof_status": "OPEN: adaptive partitions and good suffix endpoints are sufficient, not established for every positive orbit"
      },
      "sha256": "0b926ae57217956e0757e6990f2cbf4207507dde5bb3f6d7689bea6c7b69a9ae"
    }
  ],
  "pin": "0b926ae57217956e0757e6990f2cbf4207507dde5bb3f6d7689bea6c7b69a9ae"
}
"""

# ========================================================================
# COLLATZ_ADAPTIVE_RESULTS.txt
FILES['COLLATZ_ADAPTIVE_RESULTS.txt'] = r"""Altered ledger rejected
{
  "actual_starts": 2336,
  "online_identity_checks": 224256,
  "independent_suffix_checks": 18688,
  "small_endpoint_certificates": 6430,
  "formal_reset_certificates": 10,
  "variable_block_checks": 3012,
  "cycle_words": 21844,
  "positive_rational_cycles": 21393,
  "integral_cycle_words": 7,
  "strong_suffix_cycle_controls": 13354,
  "GI_verified": 3,
  "GI_tamper_rejections": 3
}
RESET [{"block_length": 1, "total_length": 1, "total_valuation": 4, "least_start_bits": 3, "endpoint_bits": 1}, {"block_length": 2, "total_length": 3, "total_valuation": 11, "least_start_bits": 11, "endpoint_bits": 5}, {"block_length": 4, "total_length": 7, "total_valuation": 22, "least_start_bits": 22, "endpoint_bits": 11}, {"block_length": 8, "total_length": 15, "total_valuation": 42, "least_start_bits": 43, "endpoint_bits": 24}, {"block_length": 16, "total_length": 31, "total_valuation": 76, "least_start_bits": 77, "endpoint_bits": 51}, {"block_length": 32, "total_length": 63, "total_valuation": 137, "least_start_bits": 138, "endpoint_bits": 101}, {"block_length": 64, "total_length": 127, "total_valuation": 251, "least_start_bits": 252, "endpoint_bits": 202}, {"block_length": 128, "total_length": 255, "total_valuation": 468, "least_start_bits": 469, "endpoint_bits": 405}, {"block_length": 256, "total_length": 511, "total_valuation": 890, "least_start_bits": 888, "endpoint_bits": 808}, {"block_length": 512, "total_length": 1023, "total_valuation": 1720, "least_start_bits": 1721, "endpoint_bits": 1623}]
GI {'affine_equilibrium_identity': 'PROVED', 'bounded_partition_without_existence': 'DISPROVED', 'conditional_suffix_closure': 'PROVED'}
PIN 0b926ae57217956e0757e6990f2cbf4207507dde5bb3f6d7689bea6c7b69a9ae
elapsed_seconds 5.56698055600009
PASS 0b926ae57217956e0757e6990f2cbf4207507dde5bb3f6d7689bea6c7b69a9ae
elapsed_seconds 6.231274839999969
"""

# ========================================================================
# COLLATZ_BASIN_EVIDENCE.json
FILES['COLLATZ_BASIN_EVIDENCE.json'] = r"""{
  "rows": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "seed": 20261203,
        "counts": {
          "discrete_log_checks": 6560,
          "mixed_word_bridges": 9100,
          "forward_replay_operations": 50125,
          "second_representatives": 325,
          "mixed_residue_bridges": 819,
          "injective_height_certificates": 1332,
          "GI_verified": 3,
          "GI_tamper_rejected": 3
        },
        "examples": [
          {
            "target": 1,
            "start": "477600323798372019637007",
            "terminal": "1611901092819505566274901",
            "exponent": 82,
            "word": [
              1,
              1,
              1
            ],
            "ternary_residue": 2
          },
          {
            "target": 5,
            "start": "284671976446135055",
            "terminal": "960767920505705813",
            "exponent": 59,
            "word": [
              1,
              1,
              1
            ],
            "ternary_residue": 2
          },
          {
            "target": 7,
            "start": "2831",
            "terminal": "9557",
            "exponent": 12,
            "word": [
              1,
              1,
              1
            ],
            "ternary_residue": 2
          },
          {
            "target": 11,
            "start": "11552796407809639191657779881942747919",
            "terminal": "38990687876357532271845007101556774229",
            "exponent": 123,
            "word": [
              1,
              1,
              1
            ],
            "ternary_residue": 2
          }
        ],
        "GI": {
          "affine_bridge_algebra": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "algebra",
              "variables": [
                "A",
                "B",
                "D",
                "x",
                "y"
              ],
              "relation": "=",
              "expression": "(- (* 3 (- (* D y) B)) (- (* 3 D y) (* 3 B)))"
            },
            "scope": "Specified polynomial identity or inequality over real assignments.",
            "verdict": "PROVED",
            "evidence": {
              "variables": [
                "A",
                "B",
                "D",
                "x",
                "y"
              ],
              "relation": "=",
              "expression": "(- (* 3 (- (* D y) B)) (- (* 3 D y) (* 3 B)))",
              "mode": "identity"
            },
            "sha256": "6154fc39b84c05eee251ad347d8fbff237ecae66233a2ac579d6422846495954"
          },
          "density_not_equality": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(forall ?r (exists ?x (and (Basin ?x) (Class ?x ?r))))"
              ],
              "goal": "(forall ?x (Basin ?x))"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "DISPROVED",
            "evidence": {
              "axioms": [
                "(forall ?r (exists ?x (and (Basin ?x) (Class ?x ?r))))"
              ],
              "goal": "(forall ?x (Basin ?x))",
              "kind": "countermodel",
              "evidence": {
                "size": 2,
                "functions": {},
                "predicates": {
                  "Basin": [
                    0,
                    1
                  ],
                  "Class": [
                    0,
                    0,
                    1,
                    1
                  ]
                }
              }
            },
            "sha256": "1b1923ca57a2135a002373ebe0ce457e63aeb47e3861fde72801a102c4fe7a8b"
          },
          "conditional_count_gap": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(implies Counterexample LargeComplement)",
                "(not LargeComplement)"
              ],
              "goal": "(not Counterexample)"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "PROVED",
            "evidence": {
              "axioms": [
                "(implies Counterexample LargeComplement)",
                "(not LargeComplement)"
              ],
              "goal": "(not Counterexample)",
              "kind": "tableau",
              "evidence": [
                {
                  "index": 0,
                  "term": null,
                  "children": [
                    1,
                    4
                  ]
                },
                {
                  "index": 1,
                  "term": null,
                  "children": [
                    2
                  ]
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    3
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 1,
                  "term": null,
                  "children": [
                    5
                  ]
                },
                {
                  "close": true
                }
              ]
            },
            "sha256": "57d10c8322be268d67fb43e081dab63af1ecd2fa2525de09e71c0e514f5cbcd3"
          }
        },
        "source_sha256": {
          "CornfieldLabs_Collatz_Inverse_Basin_Completion.py": "c9085a17ea9286d35198696afb267c2563f297236d64ee280eaad12606bcd8eb",
          "CornfieldLabs_Ramanujan_Protocol.py": "c7b4ab96aec44b17946a09d80f23a3cb2a4a85e7689daee8babdc1c901ee9629",
          "CornfieldLabs_Collatz_Arithmetic_Burst_Extinction.py": "14b1d1db4df9b2db980ab38be3982079d6fb0c4df7edf5c183719dc31fc7cd24",
          "agent_gi_conjecture_generator.py": "d27a5eb1e6ce177bcdab1807fb70ca68a733eb82657d8137883db8e1187ac0ce"
        },
        "proof_status": "OPEN: no independent upper bound below inverse-basin lower exponent; residue saturation is not equality"
      },
      "sha256": "4fb1cb6ec2b888eead7781c04cdb221a6f5d87558e9d62104a0f94f7de8a614a"
    }
  ],
  "pin": "4fb1cb6ec2b888eead7781c04cdb221a6f5d87558e9d62104a0f94f7de8a614a"
}
"""

# ========================================================================
# COLLATZ_BASIN_RESULTS.txt
FILES['COLLATZ_BASIN_RESULTS.txt'] = r"""Altered ledger rejected
{
  "discrete_log_checks": 6560,
  "mixed_word_bridges": 9100,
  "forward_replay_operations": 50125,
  "second_representatives": 325,
  "mixed_residue_bridges": 819,
  "injective_height_certificates": 1332,
  "GI_verified": 3,
  "GI_tamper_rejected": 3
}
EXAMPLES [{"target": 1, "start": "477600323798372019637007", "terminal": "1611901092819505566274901", "exponent": 82, "word": [1, 1, 1], "ternary_residue": 2}, {"target": 5, "start": "284671976446135055", "terminal": "960767920505705813", "exponent": 59, "word": [1, 1, 1], "ternary_residue": 2}, {"target": 7, "start": "2831", "terminal": "9557", "exponent": 12, "word": [1, 1, 1], "ternary_residue": 2}, {"target": 11, "start": "11552796407809639191657779881942747919", "terminal": "38990687876357532271845007101556774229", "exponent": 123, "word": [1, 1, 1], "ternary_residue": 2}]
GI {'affine_bridge_algebra': 'PROVED', 'density_not_equality': 'DISPROVED', 'conditional_count_gap': 'PROVED'}
PIN 4fb1cb6ec2b888eead7781c04cdb221a6f5d87558e9d62104a0f94f7de8a614a
elapsed_seconds 0.16765377699994133
PASS 4fb1cb6ec2b888eead7781c04cdb221a6f5d87558e9d62104a0f94f7de8a614a
elapsed_seconds 0.16656187500029773
"""

# ========================================================================
# COLLATZ_BURST_EVIDENCE.json
FILES['COLLATZ_BURST_EVIDENCE.json'] = r"""{
  "rows": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "seed": 20261203,
        "counts": {
          "prefix_certificates": 21845,
          "replayed_valuations": 167481,
          "second_shadow_certificates": 341,
          "larger_prefix_certificates": 24,
          "all_one_burst_certificates": 11,
          "exact_first_passage_certificates": 16,
          "cycle_shadow_certificates": 194,
          "formal_random_paths": 128,
          "formal_random_operations": 2785280,
          "GI_verified": 3,
          "GI_tamper_rejections": 3
        },
        "passages": [
          {
            "B": 2,
            "L": 8,
            "scaled_hit_probability": 0.73828125,
            "tilted_hit_probability": 0.8611392974853516,
            "h_num": "189",
            "h_den": "512"
          },
          {
            "B": 4,
            "L": 16,
            "scaled_hit_probability": 0.7220120429992676,
            "tilted_hit_probability": 0.888628462287457,
            "h_num": "1514169",
            "h_den": "8388608"
          },
          {
            "B": 8,
            "L": 24,
            "scaled_hit_probability": 0.762210164219141,
            "tilted_hit_probability": 0.9123269358867648,
            "h_num": "204604233",
            "h_den": "2147483648"
          },
          {
            "B": 16,
            "L": 32,
            "scaled_hit_probability": 0.7830581118464579,
            "tilted_hit_probability": 0.9161734597986059,
            "h_num": "1721962998399",
            "h_den": "35184372088832"
          },
          {
            "B": 32,
            "L": 40,
            "scaled_hit_probability": 0.7825843718335571,
            "tilted_hit_probability": 0.931213408028208,
            "h_num": "7048893370751163",
            "h_den": "288230376151711744"
          },
          {
            "B": 64,
            "L": 48,
            "scaled_hit_probability": 0.7906832603600732,
            "tilted_hit_probability": 0.9441216529680995,
            "h_num": "14585531747228525909",
            "h_den": "1180591620717411303424"
          },
          {
            "B": 128,
            "L": 56,
            "scaled_hit_probability": 0.7906665383047761,
            "tilted_hit_probability": 0.9484302937176717,
            "h_num": "3733817159617042997343",
            "h_den": "604462909807314587353088"
          },
          {
            "B": 256,
            "L": 64,
            "scaled_hit_probability": 0.792871462823242,
            "tilted_hit_probability": 0.9566638261424101,
            "h_num": "30672729057364409395289635",
            "h_den": "9903520314283042199192993792"
          },
          {
            "B": 512,
            "L": 72,
            "scaled_hit_probability": 0.8016941053229124,
            "tilted_hit_probability": 0.9646031254941528,
            "h_num": "63516750863251454116884937069",
            "h_den": "40564819207303340847894502572032"
          },
          {
            "B": 1024,
            "L": 80,
            "scaled_hit_probability": 0.8049799419441678,
            "tilted_hit_probability": 0.9672888078702682,
            "h_num": "32653865810470706361855575273779",
            "h_den": "41538374868278621028243970633760768"
          },
          {
            "B": 2048,
            "L": 88,
            "scaled_hit_probability": 0.8081947054166592,
            "tilted_hit_probability": 0.9722698110727301,
            "h_num": "16785547320077599902107738823838535",
            "h_den": "42535295865117307932921825928971026432"
          },
          {
            "B": 4096,
            "L": 96,
            "scaled_hit_probability": 0.8127135622540232,
            "tilted_hit_probability": 0.9771421793001526,
            "h_num": "4321126478008539349528353259661046075",
            "h_den": "21778071482940061661655974875633165533184"
          },
          {
            "B": 8192,
            "L": 104,
            "scaled_hit_probability": 0.8152346277218756,
            "tilted_hit_probability": 0.9788862091324547,
            "h_num": "142033903983160291376598656143913683995243",
            "h_den": "1427247692705959881058285969449495136382746624"
          },
          {
            "B": 16384,
            "L": 112,
            "scaled_hit_probability": 0.8194824420271786,
            "tilted_hit_probability": 0.9821682677601378,
            "h_num": "146200553074542011322285315181730871162601981",
            "h_den": "2923003274661805836407369665432566039311865085952"
          },
          {
            "B": 32768,
            "L": 120,
            "scaled_hit_probability": 0.8240127250697361,
            "tilted_hit_probability": 0.9853683386885133,
            "h_num": "301073986717729617704042085736964378489942874203",
            "h_den": "11972621413014756705924586149611790497021399392059392"
          },
          {
            "B": 65536,
            "L": 128,
            "scaled_hit_probability": 0.8257776343140335,
            "tilted_hit_probability": 0.9863372110756746,
            "h_num": "77240023335756773993319018751868640325416813864979",
            "h_den": "6129982163463555433433388108601236734474956488734408704"
          }
        ],
        "simulation": [
          {
            "N": 1024,
            "median_reserve_exponent": 0.6986062353344635,
            "mean_log_drift": -0.4165938957632257
          },
          {
            "N": 4096,
            "median_reserve_exponent": 0.8151128993376536,
            "mean_log_drift": -0.41377101978668157
          },
          {
            "N": 16384,
            "median_reserve_exponent": 0.866450416527836,
            "mean_log_drift": -0.4123443230092206
          },
          {
            "N": 65536,
            "median_reserve_exponent": 0.8786106802995164,
            "mean_log_drift": -0.415556298106835
          }
        ],
        "GI": {
          "shadow_transport_algebra": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "algebra",
              "variables": [
                "A",
                "B",
                "D",
                "n",
                "y"
              ],
              "relation": "=",
              "expression": "(- (* 3 (+ (* A n) B)) (+ (* 3 A n) (* 3 B)))"
            },
            "scope": "Specified polynomial identity or inequality over real assignments.",
            "verdict": "PROVED",
            "evidence": {
              "variables": [
                "A",
                "B",
                "D",
                "n",
                "y"
              ],
              "relation": "=",
              "expression": "(- (* 3 (+ (* A n) B)) (+ (* 3 A n) (* 3 B)))",
              "mode": "identity"
            },
            "sha256": "10e8c42deef77d05c3e07fabf11c906545bef658b518785e33efc76935bf8cf5"
          },
          "dense_basin_not_full_basin": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(forall ?w (exists ?n (and (Converges ?n) (Realizes ?n ?w))))"
              ],
              "goal": "(forall ?n (Converges ?n))"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "DISPROVED",
            "evidence": {
              "axioms": [
                "(forall ?w (exists ?n (and (Converges ?n) (Realizes ?n ?w))))"
              ],
              "goal": "(forall ?n (Converges ?n))",
              "kind": "countermodel",
              "evidence": {
                "size": 2,
                "functions": {},
                "predicates": {
                  "Converges": [
                    0,
                    1
                  ],
                  "Realizes": [
                    0,
                    0,
                    1,
                    1
                  ]
                }
              }
            },
            "sha256": "664f9d99a7d69408234cfd6719bbbcdfa618ad0f28dab556a084680f42baf9e4"
          },
          "two_case_closure": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(implies Diverges HasBursts)",
                "(not HasBursts)",
                "(not NontrivialCycle)"
              ],
              "goal": "(and (not Diverges) (not NontrivialCycle))"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "PROVED",
            "evidence": {
              "axioms": [
                "(implies Diverges HasBursts)",
                "(not HasBursts)",
                "(not NontrivialCycle)"
              ],
              "goal": "(and (not Diverges) (not NontrivialCycle))",
              "kind": "tableau",
              "evidence": [
                {
                  "index": 0,
                  "term": null,
                  "children": [
                    1,
                    7
                  ]
                },
                {
                  "index": 1,
                  "term": null,
                  "children": [
                    2
                  ]
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    3
                  ]
                },
                {
                  "index": 3,
                  "term": null,
                  "children": [
                    4,
                    6
                  ]
                },
                {
                  "index": 7,
                  "term": null,
                  "children": [
                    5
                  ]
                },
                {
                  "close": true
                },
                {
                  "close": true
                },
                {
                  "index": 1,
                  "term": null,
                  "children": [
                    8
                  ]
                },
                {
                  "close": true
                }
              ]
            },
            "sha256": "b4e17b2de94137cb54bf24ee362ed15bb8d36b41eefed4b0826048b43bd9c4f2"
          }
        },
        "source_sha256": {
          "CornfieldLabs_Collatz_Arithmetic_Burst_Extinction.py": "14b1d1db4df9b2db980ab38be3982079d6fb0c4df7edf5c183719dc31fc7cd24",
          "CornfieldLabs_Ramanujan_Protocol.py": "c7b4ab96aec44b17946a09d80f23a3cb2a4a85e7689daee8babdc1c901ee9629",
          "agent_gi_conjecture_generator.py": "d27a5eb1e6ce177bcdab1807fb70ca68a733eb82657d8137883db8e1187ac0ce"
        },
        "proof_status": "OPEN: the product-measure burst exponent is not a theorem about positive integer orbits; convergent shadows do not rule out cycles"
      },
      "sha256": "11e5ff0908adb3fa5396cea46dc2bcb6ee40abc4513ba4ef17784f3631f98104"
    }
  ],
  "pin": "11e5ff0908adb3fa5396cea46dc2bcb6ee40abc4513ba4ef17784f3631f98104"
}
"""

# ========================================================================
# COLLATZ_BURST_RESULTS.txt
FILES['COLLATZ_BURST_RESULTS.txt'] = r"""Altered ledger rejected
{
  "prefix_certificates": 21845,
  "replayed_valuations": 167481,
  "second_shadow_certificates": 341,
  "larger_prefix_certificates": 24,
  "all_one_burst_certificates": 11,
  "exact_first_passage_certificates": 16,
  "cycle_shadow_certificates": 194,
  "formal_random_paths": 128,
  "formal_random_operations": 2785280,
  "GI_verified": 3,
  "GI_tamper_rejections": 3
}
PASSAGES [{"B": 2, "L": 8, "scaled_hit_probability": 0.73828125, "tilted_hit_probability": 0.8611392974853516}, {"B": 4, "L": 16, "scaled_hit_probability": 0.7220120429992676, "tilted_hit_probability": 0.888628462287457}, {"B": 8, "L": 24, "scaled_hit_probability": 0.762210164219141, "tilted_hit_probability": 0.9123269358867648}, {"B": 16, "L": 32, "scaled_hit_probability": 0.7830581118464579, "tilted_hit_probability": 0.9161734597986059}, {"B": 32, "L": 40, "scaled_hit_probability": 0.7825843718335571, "tilted_hit_probability": 0.931213408028208}, {"B": 64, "L": 48, "scaled_hit_probability": 0.7906832603600732, "tilted_hit_probability": 0.9441216529680995}, {"B": 128, "L": 56, "scaled_hit_probability": 0.7906665383047761, "tilted_hit_probability": 0.9484302937176717}, {"B": 256, "L": 64, "scaled_hit_probability": 0.792871462823242, "tilted_hit_probability": 0.9566638261424101}, {"B": 512, "L": 72, "scaled_hit_probability": 0.8016941053229124, "tilted_hit_probability": 0.9646031254941528}, {"B": 1024, "L": 80, "scaled_hit_probability": 0.8049799419441678, "tilted_hit_probability": 0.9672888078702682}, {"B": 2048, "L": 88, "scaled_hit_probability": 0.8081947054166592, "tilted_hit_probability": 0.9722698110727301}, {"B": 4096, "L": 96, "scaled_hit_probability": 0.8127135622540232, "tilted_hit_probability": 0.9771421793001526}, {"B": 8192, "L": 104, "scaled_hit_probability": 0.8152346277218756, "tilted_hit_probability": 0.9788862091324547}, {"B": 16384, "L": 112, "scaled_hit_probability": 0.8194824420271786, "tilted_hit_probability": 0.9821682677601378}, {"B": 32768, "L": 120, "scaled_hit_probability": 0.8240127250697361, "tilted_hit_probability": 0.9853683386885133}, {"B": 65536, "L": 128, "scaled_hit_probability": 0.8257776343140335, "tilted_hit_probability": 0.9863372110756746}]
SIMULATION [{"N": 1024, "median_reserve_exponent": 0.6986062353344635, "mean_log_drift": -0.4165938957632257}, {"N": 4096, "median_reserve_exponent": 0.8151128993376536, "mean_log_drift": -0.41377101978668157}, {"N": 16384, "median_reserve_exponent": 0.866450416527836, "mean_log_drift": -0.4123443230092206}, {"N": 65536, "median_reserve_exponent": 0.8786106802995164, "mean_log_drift": -0.415556298106835}]
GI {'shadow_transport_algebra': 'PROVED', 'dense_basin_not_full_basin': 'DISPROVED', 'two_case_closure': 'PROVED'}
PIN 11e5ff0908adb3fa5396cea46dc2bcb6ee40abc4513ba4ef17784f3631f98104
elapsed_seconds 1.8537482379997527
PASS 11e5ff0908adb3fa5396cea46dc2bcb6ee40abc4513ba4ef17784f3631f98104
elapsed_seconds 1.5175098879999496
"""

# ========================================================================
# COLLATZ_CARRY_EVIDENCE.json
FILES['COLLATZ_CARRY_EVIDENCE.json'] = r"""{
  "rows": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "version": "collatz-omega-lambda-1",
        "seed": 20261203,
        "counts": {
          "independent_cylinders": 2048,
          "endpoint_replays": 6144,
          "exact_shell_counts": 2048,
          "joint_realizations": 2048,
          "carry_steps": 49920,
          "digit_reconstructions": 2048,
          "exact_rotation_word_witnesses": 512,
          "exact_rotation_word_steps": 12288,
          "zero_tail_controls": 1024,
          "constructed_nonperiodic_prefix_steps": 2048,
          "forced_nonzero_digits": 12,
          "population_inputs": 32768,
          "population_cell_checks": 6352,
          "adversarial_phase_bins": 96,
          "adversarial_expanding_steps": 109184,
          "cycle_words_checked": 159657,
          "trivial_cycle_controls": 32
        },
        "expanding_prefixes": [
          {
            "odd_steps": 8,
            "leading_bins": 16,
            "start_bits": 16,
            "valuation_sum": 8
          },
          {
            "odd_steps": 32,
            "leading_bins": 16,
            "start_bits": 40,
            "valuation_sum": 32
          },
          {
            "odd_steps": 128,
            "leading_bins": 16,
            "start_bits": 136,
            "valuation_sum": 128
          },
          {
            "odd_steps": 512,
            "leading_bins": 16,
            "start_bits": 520,
            "valuation_sum": 512
          },
          {
            "odd_steps": 2048,
            "leading_bins": 16,
            "start_bits": 2056,
            "valuation_sum": 2048
          },
          {
            "odd_steps": 4096,
            "leading_bins": 16,
            "start_bits": 4104,
            "valuation_sum": 4096
          }
        ],
        "cycle_periods": [
          {
            "odd_period": 1,
            "eligible_valuation_sums": [],
            "words_checked": 0,
            "positive_fixed_points": 0
          },
          {
            "odd_period": 2,
            "eligible_valuation_sums": [],
            "words_checked": 0,
            "positive_fixed_points": 0
          },
          {
            "odd_period": 3,
            "eligible_valuation_sums": [
              5
            ],
            "words_checked": 6,
            "positive_fixed_points": 0
          },
          {
            "odd_period": 4,
            "eligible_valuation_sums": [],
            "words_checked": 0,
            "positive_fixed_points": 0
          },
          {
            "odd_period": 5,
            "eligible_valuation_sums": [
              8
            ],
            "words_checked": 35,
            "positive_fixed_points": 0
          },
          {
            "odd_period": 6,
            "eligible_valuation_sums": [
              10
            ],
            "words_checked": 126,
            "positive_fixed_points": 0
          },
          {
            "odd_period": 7,
            "eligible_valuation_sums": [
              12
            ],
            "words_checked": 462,
            "positive_fixed_points": 0
          },
          {
            "odd_period": 8,
            "eligible_valuation_sums": [
              13
            ],
            "words_checked": 792,
            "positive_fixed_points": 0
          },
          {
            "odd_period": 9,
            "eligible_valuation_sums": [
              15
            ],
            "words_checked": 3003,
            "positive_fixed_points": 0
          },
          {
            "odd_period": 10,
            "eligible_valuation_sums": [
              16,
              17
            ],
            "words_checked": 16445,
            "positive_fixed_points": 0
          },
          {
            "odd_period": 11,
            "eligible_valuation_sums": [
              18,
              19
            ],
            "words_checked": 63206,
            "positive_fixed_points": 0
          },
          {
            "odd_period": 12,
            "eligible_valuation_sums": [
              20
            ],
            "words_checked": 75582,
            "positive_fixed_points": 0
          }
        ],
        "proof_status": "OPEN: finite leading/trailing independence; arbitrary divergent trajectories and longer cycles not excluded"
      },
      "sha256": "3996943338d5a6362ebbece64f2a148f59c1ccf81c17ea9738afa1dcfd895fca"
    }
  ],
  "pin": "3996943338d5a6362ebbece64f2a148f59c1ccf81c17ea9738afa1dcfd895fca"
}
"""

# ========================================================================
# COLLATZ_CARRY_RESULTS.txt
FILES['COLLATZ_CARRY_RESULTS.txt'] = r"""{
  "version": "collatz-omega-lambda-1",
  "seed": 20261203,
  "counts": {
    "independent_cylinders": 2048,
    "endpoint_replays": 6144,
    "exact_shell_counts": 2048,
    "joint_realizations": 2048,
    "carry_steps": 49920,
    "digit_reconstructions": 2048,
    "exact_rotation_word_witnesses": 512,
    "exact_rotation_word_steps": 12288,
    "zero_tail_controls": 1024,
    "constructed_nonperiodic_prefix_steps": 2048,
    "forced_nonzero_digits": 12,
    "population_inputs": 32768,
    "population_cell_checks": 6352,
    "adversarial_phase_bins": 96,
    "adversarial_expanding_steps": 109184,
    "cycle_words_checked": 159657,
    "trivial_cycle_controls": 32
  },
  "expanding_prefixes": [
    {
      "odd_steps": 8,
      "leading_bins": 16,
      "start_bits": 16,
      "valuation_sum": 8
    },
    {
      "odd_steps": 32,
      "leading_bins": 16,
      "start_bits": 40,
      "valuation_sum": 32
    },
    {
      "odd_steps": 128,
      "leading_bins": 16,
      "start_bits": 136,
      "valuation_sum": 128
    },
    {
      "odd_steps": 512,
      "leading_bins": 16,
      "start_bits": 520,
      "valuation_sum": 512
    },
    {
      "odd_steps": 2048,
      "leading_bins": 16,
      "start_bits": 2056,
      "valuation_sum": 2048
    },
    {
      "odd_steps": 4096,
      "leading_bins": 16,
      "start_bits": 4104,
      "valuation_sum": 4096
    }
  ],
  "cycle_periods": [
    {
      "odd_period": 1,
      "eligible_valuation_sums": [],
      "words_checked": 0,
      "positive_fixed_points": 0
    },
    {
      "odd_period": 2,
      "eligible_valuation_sums": [],
      "words_checked": 0,
      "positive_fixed_points": 0
    },
    {
      "odd_period": 3,
      "eligible_valuation_sums": [
        5
      ],
      "words_checked": 6,
      "positive_fixed_points": 0
    },
    {
      "odd_period": 4,
      "eligible_valuation_sums": [],
      "words_checked": 0,
      "positive_fixed_points": 0
    },
    {
      "odd_period": 5,
      "eligible_valuation_sums": [
        8
      ],
      "words_checked": 35,
      "positive_fixed_points": 0
    },
    {
      "odd_period": 6,
      "eligible_valuation_sums": [
        10
      ],
      "words_checked": 126,
      "positive_fixed_points": 0
    },
    {
      "odd_period": 7,
      "eligible_valuation_sums": [
        12
      ],
      "words_checked": 462,
      "positive_fixed_points": 0
    },
    {
      "odd_period": 8,
      "eligible_valuation_sums": [
        13
      ],
      "words_checked": 792,
      "positive_fixed_points": 0
    },
    {
      "odd_period": 9,
      "eligible_valuation_sums": [
        15
      ],
      "words_checked": 3003,
      "positive_fixed_points": 0
    },
    {
      "odd_period": 10,
      "eligible_valuation_sums": [
        16,
        17
      ],
      "words_checked": 16445,
      "positive_fixed_points": 0
    },
    {
      "odd_period": 11,
      "eligible_valuation_sums": [
        18,
        19
      ],
      "words_checked": 63206,
      "positive_fixed_points": 0
    },
    {
      "odd_period": 12,
      "eligible_valuation_sums": [
        20
      ],
      "words_checked": 75582,
      "positive_fixed_points": 0
    }
  ],
  "proof_status": "OPEN: finite leading/trailing independence; arbitrary divergent trajectories and longer cycles not excluded"
}
PIN 3996943338d5a6362ebbece64f2a148f59c1ccf81c17ea9738afa1dcfd895fca
Altered ledger rejected
elapsed_seconds 2.5603090060000113
PASS 3996943338d5a6362ebbece64f2a148f59c1ccf81c17ea9738afa1dcfd895fca
elapsed_seconds 2.438920107999934
"""

# ========================================================================
# COLLATZ_CHI_EVIDENCE.json
FILES['COLLATZ_CHI_EVIDENCE.json'] = r"""{
  "rows": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "version": "collatz-omega-chi-1",
        "seed": 20261203,
        "counts": {
          "small_seed_convergence": 15,
          "sharp_bound_certificates": 26,
          "distribution_controls": 56,
          "finite_obstruction_witnesses": 9,
          "non_descent_block_checks": 18301,
          "random_seed_controls": 4096,
          "cycle_words": 21844,
          "nonpositive_denominators": 451,
          "positive_denominators": 21393,
          "global_cycle_certificates": 21393,
          "psi_local_exclusions": 16634,
          "trivial_words": 7,
          "global_exclusions": 21386,
          "additional_global_exclusions": 4752,
          "unit_valuation_gap_words": 20708,
          "larger_global_certificates": 1024,
          "malformed_cycle_rejections": 20,
          "malformed_bound_rejections": 26
        },
        "block_bounds": [
          {
            "R": 1,
            "beta": "8/5",
            "threshold": 4,
            "tail_mass": "1/16",
            "partial_mass": "7/240",
            "tv": "11/120",
            "decimal": 0.09166666666666666
          },
          {
            "R": 1,
            "beta": "317/200",
            "threshold": 4,
            "tail_mass": "1/16",
            "partial_mass": "41/1200",
            "tv": "29/300",
            "decimal": 0.09666666666666666
          },
          {
            "R": 2,
            "beta": "8/5",
            "threshold": 6,
            "tail_mass": "7/64",
            "partial_mass": "9/320",
            "tv": "11/80",
            "decimal": 0.1375
          },
          {
            "R": 2,
            "beta": "317/200",
            "threshold": 6,
            "tail_mass": "7/64",
            "partial_mass": "57/1600",
            "tv": "29/200",
            "decimal": 0.145
          },
          {
            "R": 4,
            "beta": "8/5",
            "threshold": 10,
            "tail_mass": "11/64",
            "partial_mass": "59/3840",
            "tv": "719/3840",
            "decimal": 0.18723958333333332
          },
          {
            "R": 4,
            "beta": "317/200",
            "threshold": 10,
            "tail_mass": "11/64",
            "partial_mass": "487/19200",
            "tv": "3787/19200",
            "decimal": 0.19723958333333333
          },
          {
            "R": 8,
            "beta": "8/5",
            "threshold": 19,
            "tail_mass": "11773/65536",
            "partial_mass": "99873/1802240",
            "tv": "847261/3604480",
            "decimal": 0.23505776145241478
          },
          {
            "R": 8,
            "beta": "317/200",
            "threshold": 18,
            "tail_mass": "15751/65536",
            "partial_mass": "25347/4096000",
            "tv": "2019569/8192000",
            "decimal": 0.2465294189453125
          },
          {
            "R": 16,
            "beta": "8/5",
            "threshold": 35,
            "tail_mass": "1072796573/4294967296",
            "partial_mass": "2753984533/102005473280",
            "tv": "112931612567/408021893120",
            "decimal": 0.2767783162404636
          },
          {
            "R": 16,
            "beta": "317/200",
            "threshold": 35,
            "tail_mass": "1072796573/4294967296",
            "partial_mass": "20212373609/510027366400",
            "tv": "590427866611/2040109465600",
            "decimal": 0.289409895187832
          },
          {
            "R": 32,
            "beta": "8/5",
            "threshold": 68,
            "tail_mass": "2511580576207250097/9223372036854775808",
            "partial_mass": "30879569131939629401/830103483316929822720",
            "tv": "256921820990592138131/830103483316929822720",
            "decimal": 0.3095057738632576
          },
          {
            "R": 32,
            "beta": "317/200",
            "threshold": 67,
            "tail_mass": "5768359857718420061/18446744073709551616",
            "partial_mass": "21034184593722415889/2017612633061982208000",
            "tv": "5215588352253396880487/16140901064495857664000",
            "decimal": 0.32312869841732716
          },
          {
            "R": 64,
            "beta": "8/5",
            "threshold": 132,
            "tail_mass": "112903198535010759674616777940269998903/340282366920938463463374607431768211456",
            "partial_mass": "40000076475623938976238102102901997801/14462000594139884697193420815850148986880",
            "tv": "9676772028427162450294902329128753902357/28924001188279769394386841631700297973760",
            "decimal": 0.33455855451797817
          },
          {
            "R": 64,
            "beta": "317/200",
            "threshold": 132,
            "tail_mass": "112903198535010759674616777940269998903/340282366920938463463374607431768211456",
            "partial_mass": "71814557831819710898312607812342036669/4253529586511730793292182592897102643200",
            "tv": "2966209079038908413662044664131434045913/8507059173023461586584365185794205286400",
            "decimal": 0.3486762015768017
          },
          {
            "R": 128,
            "beta": "8/5",
            "threshold": 262,
            "tail_mass": "38529116265356296862018481514141532721513719175265570704333364714347520153751/115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "partial_mass": "394018866240418153120117653878365105660552214958076668317413488561566761402769/19395174947250462733448139988955224565422722431494794476609145321325449214689280",
            "tv": "13695291681375195755016426614994143673028200353630119522586504156429552774312123/38790349894500925466896279977910449130845444862989588953218290642650898429378560",
            "decimal": 0.353059245885191
          },
          {
            "R": 128,
            "beta": "317/200",
            "threshold": 261,
            "tail_mass": "41130692578305337643897774168843870924587098520610389383767054893429261561241/115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "partial_mass": "590389619977531727929766245591436088734022844525892233017421462960916466960101/48126087089259543722921690644235911701515337376656859428899558353288894506598400",
            "tv": "141482669782685501489398229076137359534124285337236682565164829224339626426807133/385008696714076349783373525153887293612122699013254875431196466826311156052787200",
            "decimal": 0.36747915304301937
          },
          {
            "R": 256,
            "beta": "8/5",
            "threshold": 519,
            "tail_mass": "4863714159225208429413739931455018275335776904242813209495203707237010358935278107925145283772809687355125963898393024716746869536578204987248952595809213/13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "partial_mass": "16528632054867937627745653836654916882039395149828389337907612336047779307884383610629044662458646354292394776284125804052638415561631458252402983047944273/4407816856968628796484960718160171914408841513519749322926620824623529924886678568623616175522369501853097973378807289218171588974427434869890062110750146560",
            "tv": "6461898647600620835190050625209968699594704209678612927837823324360859739231428246364082226811079324289160221631523330718732687102846865391241984595680892187/17631267427874515185939842872640687657635366054078997291706483298494119699546714274494464702089478007412391893515229156872686355897709739479560248443000586240",
            "decimal": 0.36650221965237445
          },
          {
            "R": 256,
            "beta": "317/200",
            "threshold": 518,
            "tail_mass": "5084573121885274392736025508130297719386444835692983130068988780292108164996535348594069175403801429068253323627256717658355902804651428723621113303434449/13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "partial_mass": "20696815360239295658748976240112152655708171561071290405872161247622107273997728073423279799928119297534820461788299483991718415449756726657341664113378997/10977642742640501375276232967281036516873730765610022078011165932047194299622716587256534581624152181421213583890185454136510991552281254143642550123731353600",
            "tv": "16734764235615230818845479444087173641613439523138804912599426900447142669459644178939269668647162157388668916726418948267082455347032455976488512725201336463/43910570970562005501104931869124146067494923062440088312044663728188777198490866349026138326496608725684854335560741816546043966209125016574570200494925414400",
            "decimal": 0.38111014878021854
          },
          {
            "R": 512,
            "beta": "8/5",
            "threshold": 1034,
            "tail_mass": "32911547129319846131951992157082234948089640526712715240121476660730376087341136207117159680908561043614992069627717004915825801774537533144617329780467334018857469670771090523073506023876860504268402650489299518151876089588591072645939934583137780646552511179152153496082548545489447275209250071459480599929/89884656743115795386465259539451236680898848947115328636715040578866337902750481566354238661203768010560056939935696678829394884407208311246423715319737062188883946712432742638151109800623047059726541476042502884419075341171231440736956555270413618581675255342293149119973622969239858152417678164812112068608",
            "partial_mass": "4698642439865697480792689987903258716885392223502195816105338418751765477918640476322986965323379014854761487068727231488691442506252377761902657715557932746411932973392782255150637342029163767044932444830597377350838787786030660584424789986901216554248150986333627040008634299610879769701801063973356980301329/469197908199064451917348654795935455474291991503942015483652511821682283852357513776369125811483669015123497226464336663489441296605627384706331793969027464625974201838898916571148793159252305651772546504941865056667573280913828120646913218511559088996344832886770238406262311899432059555620280020319224998133760",
            "tv": "176496918454915294289582089047872525145913315772942569369539446587764328653839371477474560499666067662525020090525409997149302127769338300776805119169597416324847924654817874785594338786666375599325994280384740862103631975438476059796231248510880431529252259341507868289559537707065794546294086436991845711930709/469197908199064451917348654795935455474291991503942015483652511821682283852357513776369125811483669015123497226464336663489441296605627384706331793969027464625974201838898916571148793159252305651772546504941865056667573280913828120646913218511559088996344832886770238406262311899432059555620280020319224998133760",
            "decimal": 0.37616731739569853
          },
          {
            "R": 512,
            "beta": "317/200",
            "threshold": 1032,
            "tail_mass": "140107257030975517431865804141695507706978417010296422173725600756443598106779705968629905501821046343179136721822442344615620714601997131193376739450578413897481833623606413768374377723922254030198331441196015769002779112833923024184909634162187208524119654618132619325576420978180022362548531983212826178391/359538626972463181545861038157804946723595395788461314546860162315465351611001926265416954644815072042240227759742786715317579537628833244985694861278948248755535786849730970552604439202492188238906165904170011537676301364684925762947826221081654474326701021369172596479894491876959432609670712659248448274432",
            "partial_mass": "713402520422973952208275510465684912489134980113738159469703595916484558233399141364622733571175168609890502469634015629439046272799807964592515171303046491382646619811609050112401929551924978080534961333769060685729509380537987378896911295077431609921965994880861741775777298590308392811157596626244702740373/584250268830252670012024187006433038425842518156249636138647763762631196367878130181302551297824492068640370109582028412391066748646854023101754149578290904227745653630812827147982213704049805888222519594276268748723989717613004364790217609257688520780889159724905469279828549300059077990714908071278728445952000",
            "tv": "57096923798939547444747551810180221234082265655461356047943451206284332870437605335097054793507593869068996918857775706407455676875261286538457429194623242268697656564543007855930191432731396944288205888319323671328811391933915725419843766702157911365404101187336592036459365347033211182988130517336771810656437/146062567207563167503006046751608259606460629539062409034661940940657799091969532545325637824456123017160092527395507103097766687161713505775438537394572726056936413407703206786995553426012451472055629898569067187180997429403251091197554402314422130195222289931226367319957137325014769497678727017819682111488000",
            "decimal": 0.3909073001421479
          },
          {
            "R": 1024,
            "beta": "8/5",
            "threshold": 2061,
            "tail_mass": "97959342139640858215878495107884266914299133412714116911202491530485565182438556580254929199333409764768184912638875951191859076183473910294726494960341583843696837879115993619700232421905875489196471055588846719939232185536761869807470433134618730637432924917689589314965303572897490063809989872505845213288020624825844567708451655069743515534066242541278943522207007420343444624076089532947291182059902494883175298730271410056773539024790411896560013126620964837217543570032265686713266250432491197279974444811261835032619134811436503114959457108169492833924052921274447647702976815047493863479716439119980441551409/258536048570488058405719013509359615683552821357723872257042763420197241110943127145577611292183307709509743687375184155952956473203927368760705219091586264965047018938407968734001582003117216854368461107072540546214337749140958049294704754707809363764653166816290440343100607132328526468860419192991443084175314667117346739365479798292516555958849408282610576464622445274648209541667682513202068742913416933807548829747694858860786809218413167235229580905866297849817005477686561677801256813815450587757428340645253583480367978146823989105724201331115498684348817083465836837162547828839617185548446828888476769845248",
            "partial_mass": "2801196165165546605964875773122958221434121899205317921720589280702091232777223011045832231920044116610875174253727816306289751962082779286731887651635163519792376777812263917707551583918660490874619886565479059129854015775863599675144595029052804222758965605242539934342872935440012581553976406732301365315900051380505361166311539004119037347038268671622850400315902816374286348233743092811083768137641221940276679662191293573997990463822330855591941846555351732287542074299836064788707611373891932670288557818990612068986787079519229585710073935126208988861785845195988236456598606733428662619281276316529406669347537/670254705918990291416826542523014803659610689369899138826383364166861347580120057124909957274985225236904010509520164924308039656781181703512128280494937391921884396597822658942899101343081384694950235420085561366060670614647933742796522076579995775559863334971232966589488323990561704870520636757830316195724503274501721421805006377073349171323317090972667919484533689374525483236773466915476363216003033400896070341120898921596589802898736136057332688498458377175650586700902411149699758289816555648761132973122819915172853983345641191756589991950916930339174308288885182000343905246266707553534348403893376025823805440",
            "tv": "513521581324368943061259748680625840393509250543333332028026097146971837936498361890713472362383817863544789120540027439542368813935477783451620651672641439269152857958840954753560808275419285393232942196359128361144626913559837494302023385861103726800607646908705600466780844896353511143962750302407410161530187042483014805900944909544858202738210004919777022963275139107229333072302010413953872315255876879849817283240839848292366780771182947394847551754640406145548047559216969715185700731240250723237244611984373838782103788156336727822484932976111238321619786087199987526253131999488113007380892289470157402782750739/1340509411837980582833653085046029607319221378739798277652766728333722695160240114249819914549970450473808021019040329848616079313562363407024256560989874783843768793195645317885798202686162769389900470840171122732121341229295867485593044153159991551119726669942465933178976647981123409741041273515660632391449006549003442843610012754146698342646634181945335838969067378749050966473546933830952726432006066801792140682241797843193179605797472272114665376996916754351301173401804822299399516579633111297522265946245639830345707966691282383513179983901833860678348616577770364000687810492533415107068696807786752051647610880",
            "decimal": 0.3830794299461698
          },
          {
            "R": 1024,
            "beta": "317/200",
            "threshold": 2059,
            "tail_mass": "6394213782854356178321282221308072508878254066068721774171649002862244297725364516295709817581276251092483732773955711303766243004145729192008055416874908158642191110153162448818211402606624185524603142134054954894514439457835285976242772220513934345258422687517997294545925213048919746330043024017354120015437813927087596251640834160971706314951652127404513894408249171234394533487119867685449250333245231212460303090033220839511306991103584767197176175074764936861524966115624999252956298973445071124351436981690178670931626734571521002451670198066512814501591723437236782086144162734941459905900372812050730051999/16158503035655503650357438344334975980222051334857742016065172713762327569433945446598600705761456731844358980460949009747059779575245460547544076193224141560315438683650498045875098875194826053398028819192033784138396109321309878080919047169238085235290822926018152521443787945770532904303776199561965192760957166694834171210342487393282284747428088017663161029038902829665513096354230157075129296432088558362971801859230928678799175576150822952201848806616643615613562842355410104862578550863465661734839271290328348967522998634176499319107762583194718667771801067716614802322659239302476074096777926805529798115328",
            "partial_mass": "1827550898386439232772471206450735187347735485951080103266957834357490536159431239449709777581050426705631158668012946513457795314533106964571648368281580074785105476720198366132513494905308037186047833143585991426922263534809869356666272180411606553279932463544302912748770747982192745119398803122599412247849959556972897671042015706781037570163664839685545510717702097344899027465293050762624477531829542657889619683459990444607522298300204038415241067086391964004720019918405472067799465652842091592154769555511586127557390922636941346952723528200148618854871551011418989789890262735811128739417341334763429896123669/836202532095172313905997434319335006976491156578888149331372687937200451718206676861477586523155385872945577238854111254410343593018952583335405942999349325746323951878913273874036366791332248263347991393187748329161998657377786190687560691008070910926300086421439392984716026193625077797720418327331698725379533376457668360135223722602358235679403554914068583252763221435190302736331410628637941090360582895283790746215200559127857336065805087776445675742411307108001877091892472926638440007184347994777932289274492059069315179318633839763826713680326691057190705254334816020197615633903136834508257712186167052468224000",
            "tv": "332728114161099371460898826159143487521797383405007431916649793732478632943447044957752692837412096420741664329720221006483360870779074592650988516191558077284518495427146355092474953579798109638084260438580929907218044505477785918627229734592007708920403306542600662905500400523263789617699125296020675123046756830283756003693455183537066839368911662432869139546344596708724816135423746203484623182277270257902710304592679168889317659087910715740869108127205477446588637016401999183408287937528624522277341633357978332348269074436713153223826656278142186769312243238888422462747850684269031678869761634358388710087071919/836202532095172313905997434319335006976491156578888149331372687937200451718206676861477586523155385872945577238854111254410343593018952583335405942999349325746323951878913273874036366791332248263347991393187748329161998657377786190687560691008070910926300086421439392984716026193625077797720418327331698725379533376457668360135223722602358235679403554914068583252763221435190302736331410628637941090360582895283790746215200559127857336065805087776445675742411307108001877091892472926638440007184347994777932289274492059069315179318633839763826713680326691057190705254334816020197615633903136834508257712186167052468224000",
            "decimal": 0.3979037390946694
          },
          {
            "R": 2048,
            "beta": "8/5",
            "threshold": 4114,
            "tail_mass": "102542287314528153596962712401934633958144709922219777866090782801025798215875395844278299401846651158015125750326574490269630908879628478448039725452694454653774731216669456307573063739389019509842253063000545362174911933430488736123441138559173583621268397847684244083087318554153002855210240866454272528704631570398677576937241509372147151342579933776342629504469286232047783185419491303706929747152534249825451000449795282868091122997373066501767402736590861898937075791030547614448220598681318938684537979358580838794472334688455902445498797579986959085029837138656583157192661314950828288000873658627274768200635645546728809982617692910294591623381994750482507158892952871247566529726656493374816874264078671379826567892827184582421472921604745115520665388939045081548130402547728296001154994371555295916743576305547496974865656495095669440235543057495985784049894983510152231516582354763860599716853228139129047270681397840186514004068338045342728400897578316500833795556378627826777676375848956087095341260844109640838237935498844328136018693216951109744025304143713614051426545669974046996265117776291292772803939059128885774201694508464619669327182634656024136058259258028198467037360050840155653280751964814322926460753980463/267363553641767041713088693943455841940470847756130247778363771720692200440718708953299663855359374935267867318896451286524818800175563163459388438489949511154164985995189759575132567074402231888493585923035122233952337622885814462892117679192214174079182824628685748242248716477470363933303802312601095425711856378081737673202407841328706800793492340078802808141574834289423110404088934366134839178673621903330634620497468906095231163926479839395711097625648394585346154767788823979093465741064440854597004997115805790569454851894731987414320151509416128312657534168670240140857855564905560264924824492670001821958094465513790876371387349857302427807258325573170610739792171268525569708850044180459938923358793056031944707816232738677755594371430300557259333403348770327189573858375626638041544436306824836368697156879717095932849408543478629296072417010800797697897714092779474700946340448551632978273441547751146531053237335771248826994662392806856055235449145305668416783334347774999244664115654303953335923166068648768045652242041118574890381006737464792722367071564002537681797201268992624877213929183781986580073454029957883355478778277914400277991168333417847600570028343421826849690347720124936559639102414005335143207472726016",
            "partial_mass": "3086880507804206158983594365752058789172393475083521846888813539268437305231679648119451522696349250036592944736791828613871954330213547813292136210516298438170422466127142262075171711947667085920399487948340499208611404716885898294822050606923665521505522158625124242222450021088955271569705421451130451781079757771521731721690250556013421557023763748254134099988469183782167957102842029625359853615999698223428761477893056482000396115864279469702707412171576645018573774644958246266278275150894624157927475047838140443845998205977762557364298066858828261152196902823451176395414972151630410528279684048027540263289648221008369194020097943032168752327784565860622491644460189199900579032401281703865042404751974883203531769362274586409980372250398289760382520909681374852812397770291990609805389407120968408486054451221936187894739174187589777574526062612686785151805323948966905069101671532966861270658675270748478298359029780690638927365770268520640992025605564820811585130969306029217506383285117455470971426470289844064548655041727700312666178480409867039227672157297040309647222302390957514908232203044258313257749175207077566616610271353581495517109478766441862640051155021793472457870099937265300183683775534594107303479323787729/690466377279863385224051552108974711811265964330206364887624440468687607638156065871896381906465585770329267351050085447450344551453391869633870642400294612555631076332577554102779854469643763852034685646238203169181911911102615850418893906513893104559489644603580944835607310303067214857757069472292328936900869096396087541045218250231385313049193968253508252025617009552435182618559673000543222178924628565351363907434713449990934480840134185239423909618236979016656444687814637926008875276298918506996765405051568454145617155018145357497481791273067151367438081990590895163765411996368609384168359252320279705206778957189364938229107831006483519812244625792713102235513282300967283773105239096037792269574083067202497207935421047635303822464218751189122228514148199369967074489255055792742288506762375139922160407641869400246583597563533560157107016930393060054820846644602993415193924208384592166391162797067335916444985419629250095713715629423705762645547417751888686342960953128935549345078677239959490021576372285443477896915071188719654408949899502827205512962314036553563241272277173453745404972117116980343039695032366233765523944902713938717912192221051591428472098196886867839325322987222648665267981984168778007333298314936320",
            "tv": "535804674995146325646279598287496501972162213698432196372136520245835122395459778831936319455930651731221310389910340899470387553023708186810709454384199455163087331666352026352765217637839619940176036046294497794050642945602246118667217581871978890446862319200539369173590900374378170290300304918138578514321581576652213148324232897019166879798472885451317949590560801756091136066897356642897011851274838796795311940278978748977691442513160447421034049958834954998047144009962694921157615942490801566621493613482746313261141605077830261245729885634350300196483502626808154359690925636024288928581071814905929258282862405690871041948260579767735903239423572017963394458971021958393482284102983351688659240383470287443211286705176957541026868384589305101185001775689530595901718324699600630065576324743325040226952680520596694250970594145544312213965632017192140144921318237727870085921351205421273720078864273880098485749787479405944622685744506541236474174687203134368429724310634224783741711247830093100789380465200405983058596246934986355447868907426372215906346040216874897194912552990197867765525797720633043798047843590814850156984972678926923583109117265531248388021011377759232027163704862463934549562451449335166129776752956666853/1380932754559726770448103104217949423622531928660412729775248880937375215276312131743792763812931171540658534702100170894900689102906783739267741284800589225111262152665155108205559708939287527704069371292476406338363823822205231700837787813027786209118979289207161889671214620606134429715514138944584657873801738192792175082090436500462770626098387936507016504051234019104870365237119346001086444357849257130702727814869426899981868961680268370478847819236473958033312889375629275852017750552597837013993530810103136908291234310036290714994963582546134302734876163981181790327530823992737218768336718504640559410413557914378729876458215662012967039624489251585426204471026564601934567546210478192075584539148166134404994415870842095270607644928437502378244457028296398739934148978510111585484577013524750279844320815283738800493167195127067120314214033860786120109641693289205986830387848416769184332782325594134671832889970839258500191427431258847411525291094835503777372685921906257871098690157354479918980043152744570886955793830142377439308817899799005654411025924628073107126482544554346907490809944234233960686079390064732467531047889805427877435824384442103182856944196393773735678650645974445297330535963968337556014666596629872640",
            "decimal": 0.3880020031576217
          },
          {
            "R": 2048,
            "beta": "317/200",
            "threshold": 4111,
            "tail_mass": "419292932020737499991695945030335903149331514771880707096597051490153432618200620575799162835903688664788012537638882619887678355489837051238048743077284607194822394492368545198266720575058416660285645980825303583419504786312339531669023781688426893947451072538472468405085894366054681241284791956952423279910442205604594037431949100117796863409327577296718493935662997748348713875698281999115485658865608011421175490861581986976873149400748921063570108626760385930858587089201268895389791811038818057845001636662728038281215356945409425264505032753118170746757520021574984679306664413842529267531713381377914924004769932074677679729274309242377209590326534568432715509767144897286229137048376871307853418671377854615197130660793343118502220042994677041338712032350334016640771134274553417305446053631960210417316865059235848280103965116854155228507761429726050923785168184629411030349841743869048895444531323063993034608588701424466162620488701778754646620114748029307117384383162531695240780968959917614401901451158225246822598981948449795574605709051300038472676250012444076121277931823587064816912867910044877654526175433335782236931501375843934956783090310779869382648688934406596433804558296467780481432072543570133042168260473/1044388881413152506691752710716624382579964249047383780384233483283953907971557456848826811934997558340890106714439262837987573438185793607263236087851365277945956976543709998340361590134383718314428070011855946226376318839397712745672334684344586617496807908705803704071284048740118609114467977783598029006686938976881787785946905630190260940599579453432823469303026696443059025015972399867714215541693835559885291486318237914434496734087811872639496475100189041349008417061675093668333850551032972088269550769983616369411933015213796825837188091833656751221318492846368125550225998300412344784862595674492194617023806505913245610825731835380087608622102834270197698202313169017678006675195485079921636419370285375124784014907159135459982790513399611551794271106831134090584272884279791554849782954323534517065223269061394905987693002122963395687782878948440616007412945674919823050571642377154816321380631045902916136926708342856440730447899971901781465763473223850267253059899795996090799469201774624817718449867455659250178329070473119433165550807568221846571746373296884912819520317457002440926616910874148385078411929804522981857338977648103126085903001302413467189726673216491511131602920781738033436090243804708340403154190336",
            "partial_mass": "607605349587877281290672082203147568311165445147754322782020293922304309219051429568202541958626115271438628526755759424479604566449787641648113506986416342966716357304132735808663282757547545564252351004872300626913982897576495777795342468392370609052163635532428728207334213649208885039212244235437888136197397844330177018189805958155346122212557977777724490854200291078140844595416269634273495187816534928666079001810550830551951751118314220460436904477762073892324877177870246725481814759619174629777692880748100963193626639067752303258664177687419374548063145729904298363910105266466589284450500238731251224732918165905218569878026939806427936011125082172435172748928111298321893947137710271838040600343610494630494359640546349498699361011121151658236489199236727076276775097755013149260247864182649418545657208903669557929126693370933112044311410958123592119299988987808485014884587662992280931126668273344278647136866717271834888102897460506250662292785626313154339920904187081086218645792131713473887960091486959274070756468048022265979006871673688753440579178887155189487279955963983560238288046500674892847898738623221732095140463432939617349729599326052666891134731816855507228519912822103711923973313788345252806685087436949/430914852471066724261017168441679220252493249156950547786534735202959382429064606695825942604379992571451258030377639846953672800595458442356811209847473313680501848521934745315233192089446722176533021686891763413002869153135496278864405290760576438379182943132014608299811798510172938120629487633512546768159031021861425640481693263016501664091386482486382963434428814952406153721590212185418885332502876552008671267254904963495673352484631178651056245626337998460600872879647143647554546737356204283620016647695240114019363562077212570340423806690566775553916010148411488602023246898750133458234306975295479498984022564339805139026696955277824147317479629419883570278274413536693945554185657143975667186632179745776485884550693859290788899365828679726270316258678525925775070992053841995531020446953890341741111120814731538210522132675934697060779215854126598164658581385471918990665859644814077214201648369539543198095959862262567445382803528406675032774009052160620268612514655827987063860992652210199790632415312205006623578574477209078124106263202648333895502553622294715029334082982759207126322137426673623683352762237346182314338062177607349823043578337375796562481225369124397492899365114545112595730834593822661250341418932633600",
            "tv": "173607869101344169777864419001719741207725348440025734070837963738759610607488627479142937128052488058362972601556558728390135694041556554982467024900674045271550436324855394484613512192026650259598109882693392559145801657730047786544434554793037307051770476164906169192145774229083370365193317405674007733427245851876785676862612004666758331964901116370403775088708753162046820189708527422469322878035766400441043086531299278657209813193867319051289463723879097308964577910182313792963309915994235505296625368167789689558023082914743681167393440691623976624660215906631742977045839842417894165068035441395258948869100992139917229226176606933211264612979853245107773592078852095918620035893298007373458361144154113308860830470283879720192715350750724898914589073746984542342258945099435753129487289592729432236730595732344380558300022700584957559326613776863092203273060381965903476137229291183361855191540292169547804726640564925006573585316535814420417857752130663205270972717397047658542564873584993721176112498839370696113075096419978407920061322426240084627266799934021580997126554626376006503696537346185191413105398722417565483053077931106147180518432661553826774171983786153017195816280665944709938562846445265382146005309358596749/430914852471066724261017168441679220252493249156950547786534735202959382429064606695825942604379992571451258030377639846953672800595458442356811209847473313680501848521934745315233192089446722176533021686891763413002869153135496278864405290760576438379182943132014608299811798510172938120629487633512546768159031021861425640481693263016501664091386482486382963434428814952406153721590212185418885332502876552008671267254904963495673352484631178651056245626337998460600872879647143647554546737356204283620016647695240114019363562077212570340423806690566775553916010148411488602023246898750133458234306975295479498984022564339805139026696955277824147317479629419883570278274413536693945554185657143975667186632179745776485884550693859290788899365828679726270316258678525925775070992053841995531020446953890341741111120814731538210522132675934697060779215854126598164658581385471918990665859644814077214201648369539543198095959862262567445382803528406675032774009052160620268612514655827987063860992652210199790632415312205006623578574477209078124106263202648333895502553622294715029334082982759207126322137426673623683352762237346182314338062177607349823043578337375796562481225369124397492899365114545112595730834593822661250341418932633600",
            "decimal": 0.40288207311907603
          },
          {
            "R": 4096,
            "beta": "8/5",
            "threshold": 8216,
            "tail_mass": "6993709501316995165228672816684551285780447074827637055524089814631788067144415932166747765414942707943272142287044039885212498721394505122461193576708676465265084151394201474687731040257715604366174421604966568525157585856636785653663587581093320586349912052578611783926869090052051447456582247193727333880081610988823847676448480854877853725343419026100229488062561124476313674528160075221972313258348020136305081415987358152911656443262711012595693744990033703310188184722101575241408962536555539124372458108084004917009918600778133676654919244706030531658997371914582296233785282894050224298614937980063832352248297326415532058522069024138214078841415730084694527372094349680131713420185166760365117955337745574637342961341478148312864873460510789120122118083313754060606091702146218701143266714705875822236327101554349194581346706142961499313145443641070775264196044399677179485212289622622266076591790670844909169810557954220498141036954873298936105716550132782270504641159292788603608842119268475076042734574400250410341708673544528876955779728836417559650766764010473143726636445976423409289310036805938460361720974543693798696688196647459425674158605473520904278174430986343016586796499678613061699339211414159218498964084737618773676786114571893545945998458481791875523159837389529464442388761774547603369858059022957311143306143496166184276007514824900366720222858133465490154028321028645585263886648134936890657090367773425344345556642655436458994175664792321131964842609598931303094061580724282311171177304802892763730127775098606736218123692315575520692072174465974921147867563715685152326925473205139020697196730998223782416699848982093976997010777659938453655894825735044348642426505445590577964653010620899770863547458164791453520540185006188313146233717565183675724136888755297748070929153873975181653967033949782563901193257260055786071014670568096361976086819236970420889199899769124042477166501355941657724410842899679412726965744216775027585915184046930165488058834656601245857307822289322293683090112210392176828985006829931726800305043834747639321613128773327159666707608125238575733018870485530963314245944624509413554312833213477481234626585550405238006861456854832830161374974221883438940786882573053747844283589253099616908260328100416596627878006880911566095179680284935236950672236239166655867381838650960440478171846132432336410853758619693252839232814031431154601972289209591448912408662754091872138880930570551353949398138572341033807007/17870817453988510588321533865718298418352360030146276432803148368932394301015970532823273218460909358677316268788236702074632123517782983698202292471030657828108800800230489940600583376536341793336473216837085400215910589114111173593027224435128505155877277737546545843404965144166834763150146032399251553523310618709122673113677911037780951283260228162249543611906931404845362319840773538703237377136229505543009487107111331694279397481488459006170341270582657798019602553943035824234786939193997708924776345148330432398541252655235812663325372607708294335176659073100740226859827149225346998528492341093355872116613371365060591069258498585171091549893893000751758873794906335399962647093512896600926182375363525372992654232574466380769941993647954900301863783094804404158357698457704201754871677285558136823130045970137190623020363066825247245378767049212346733542237223489974422085974070143097422632789094480625128619744611283163994256019823795208495546003700794535372580133841974517093826428295810953075271255939908576157429985383457220384565798967433111489052567765334073961276134797965978734336965929636906108308906565144668902391875677806523752584928291288333288686894752572684910066194067948420065223656911599127313680236100443830313414468567174416278469509198278635155650212880555931084093220432317834952053692111354950798372274796441210379984875153058260849440459568290415140625429058748821527255731126473213185388204909156316030146512408227080155567946879645610905737991866753148043913124043974735737785364802155573709260052777846262065534415040324924531720241060623003729183724155999165318424964189916023337220801094700501518178762622898604533479393000447630816731600699190619331791290879702836743423356007857269261293096742162170295436950879517920413074662132721627894489685223354474649207093756293510292103705005402963617214168536355780907903634136042456323696911455632499180362751857644320102273273669147113951616301936213189021322192771553162932299538012193091879331047110754927858003275250765364872648875025790469660542830179983997402720759053418055042513806900647702815210945550984776674606510154735572677882898412884605440966726254875794224065150364407128522903269512820704208717721170434819710323894120405186233907545525275532350907326870697861793598875873995580500383176506901003141503350021575779077951393497547000867875396301995638797360129812926533962360351143943108217194466741899536062932283907589583774948867286428254161903708823154127550808064",
            "partial_mass": "6991182910491643999961429117117513332585012094330072346192278973177917826220637826442800722539391975445958125277378203331696132048832932702428237450540949668160050611989300180070219157508605210943636317321981824946173916849500686788426941746013142848606584378938982583135750931579916891006370303319723945065395041174840032399109489176714779009021107747447325599649184093549258704701184657880585032451449513431177154770482509186424012703814255775484005322804467371427903021820659006868298099248638580954244474748671344702299480442369595061858818455229208303398591717794864816769718155564187534604889907083676461289796480451688630704497722505838042987947153706084601149084100225454565426634179313432566318925214101681094901807055595736552423958632152629871908806870121336154373604189402134609554752593885774318594314856972125132089387748560866626236858630407196110121281465721364416374168797557162120917671159170659858500257313252861074863746397907816788107485934448043841846329962057611292608390098836429420879787965272142855243900062327714006987244860311943112836281372188132105150000887709694552191203404702700141545266168780116376256679547815412623092525239677530583613994070454557088177240679521388072506579193947254638714871100284743365416792088564290984502886793543568225161559399635526710658482773229182916811503501881492872771477999566179346626072864779074968378598085841338603366336995415800005831021546750924376739672604340553332387754161994691571766489413511729217037443429748257793267293552287933893124108722256221657271947538417706802029766417531856704645636689443843694474358210310185487535692356810050604921098929795342085255912593207056252573084916989264798004819540242507524504553174433458606569692715633053690997480452047889527224891351123451626455571782842554841015986440564611017398748552917236366652262535501556269944507180091051625594965128862016993874155326641060287871258279337342382154662440602867997411984471374947206023114938172008043425063964985249775743193347541825874164555820268119506873890930344041407365147756048137054698765872724853681832971742482765004804347103750273094175750168098130826203354538759874484532208919876774799345909104951074059197859132163121488277792254258598362107264184095544051175490718523426598033730998628074860271526974517264620217147886209223919820077844997122760468839903464191838484051057431216298358606600571434419925847446393055016829735091429146395791757332424712516481633255068708289228039073708448001020241/46017354944020414764927949704224618427257327077626661814468107050000915325116124122019928537536841598594089392129709507842177718058291183022870903112903943907380162060593511597046502194581080117841418533355494905555969766968836272002045102920455900776383990174182355546767785246229599515111626033428072750322524843175990883267720620922285949554395087517792574800660348367476807973589991862160836246125790976773249429300811679112769448514832781940888628771750343829900476576403317247404576368424544100481299088756950863426243725587232217608062834464848857913079897113234406084164054909255268521210867778315391370700279431265031022003340633856815560740976774476935779100021883813654903816265795708747384919616561077835456084648879250930482600633643483868277299241469121340707771073528588319518794569010312202319559868373103265854277434897075011656850325151721792838871260850486684136871383230618475863279431918287609706195842374054147285209251046272661876030959529545928584393844643084381516603052861713204168823484045264583605382212362402342490256932341140262084310361995735240450286047104762395240917687268815033228895434405247522423659079870351798662906190350067458218368753987874663643420449724967181667950916547367752832726607958642863057042256560474121917058986185567485525799298167431522541540042613218425001538257186738998305808607600836116728461053519125021687309183388347818987110479826278215432683507650668523952374627641077513777627269451184731400587463215087448082275329056889356213076294413234944524797314365550602301344635902954124818751118728836680669179620731104234602648089701697850694944282789033760093343562818853791409310313753963906673709436976152649353083871800415844779362574015234804614315141720232468347829724111067588510750148514758645063667254991758191828310939450137772221708266422455789002167040388912631314326483981116135837851857900309325033519546998253685389434086033434124263353679698053818425411977485748961729904646386749394550671310381397211589277446310193939234358433770720814547070853191410459375897787713458793312005954562551491734473052769167834749168184793785799937111763648444099645548463413177859010489320106305170126967762188348355946475918995513313337448132013869660754084027360043354552311929727584495803586366692046994118517105375538619788486679505270083089371126305557631125724838256183527234779145477638769903202334268285824953077904195653503659275751860391305362050631062043178220493333262552754466902050219621878443330764800",
            "tv": "9007896574400877097231896966039918537108618114887747745160361775825016095361545831577909148333008432464685862257207890453876940169819841811520000848737691423862875870226029048750488823910563143226921385975055447888613478748844611872486082481530656826349815059884432163097411828907806197045852828413583804343137771668698123899626973845243594060884162549977769128680372039810028485307356689177229645836348800682208380900468964876466969677052647556604697699336070626697581239340616107626748188315439575913106662051532492003001419938723031906224137936786628913662658412198922138809383410803871757551769177602874022384164581047985841840699412729830869648002296329337086504566113525325896863741805491860686372526959954478186126513630680913821089736559723717307093181435701519021107529868607957645026733271480758008288568300679710650589528578033343363678793188003082221207713047897445050795397907287904748634070766068298150485381222022685321894016952598326288630163801263181195195648657570494132792688423607579875115460658522958474742571867219744786084060023307043579606780349349578238600619424638499986736082274089997117786488387809395824010114392957511716867025467166996929549956576930143912399589113675975010974152524292703621136773694649826542791570518555595085897724458692078823848649070338836948824904772171344630797098002742998284533392398751097051928672711769448759636476228889757487874994631822089091030169570247106708909373684810455407511098054499871786740884413126869322013253581573498181630237931958657442579452834294852544131175484208665026281849137065069411243365742969664632825116667389099726364684392930021514450101340625110790904129011861049523509937918695665391480966997903990852639376402348414598432775597532224981832316092613192941171307933871029178989003697256595259915334237492728156150020659889201664562808687478095829157758572312367350379228870920855074541148857430919947038780500092415875880429201716076318318884952469024717488979953148183852038578331442915212953747346294145016978366099107636512870415464936051948371000770171561166782742126873600012467493389166900100573288219013119802803349670834170180680193330973435807193443877222290644489254683448622280963433055266678829576909175437804226817316743404854472375102866522627470068402037928600405588528697346432273657652412309958729533900543080425630809488537214843663034888277424222241278153517523140780240475171788664139058454189903063563672622031962105641637050014737119222354464122948743305027031633/23008677472010207382463974852112309213628663538813330907234053525000457662558062061009964268768420799297044696064854753921088859029145591511435451556451971953690081030296755798523251097290540058920709266677747452777984883484418136001022551460227950388191995087091177773383892623114799757555813016714036375161262421587995441633860310461142974777197543758896287400330174183738403986794995931080418123062895488386624714650405839556384724257416390970444314385875171914950238288201658623702288184212272050240649544378475431713121862793616108804031417232424428956539948556617203042082027454627634260605433889157695685350139715632515511001670316928407780370488387238467889550010941906827451908132897854373692459808280538917728042324439625465241300316821741934138649620734560670353885536764294159759397284505156101159779934186551632927138717448537505828425162575860896419435630425243342068435691615309237931639715959143804853097921187027073642604625523136330938015479764772964292196922321542190758301526430856602084411742022632291802691106181201171245128466170570131042155180997867620225143023552381197620458843634407516614447717202623761211829539935175899331453095175033729109184376993937331821710224862483590833975458273683876416363303979321431528521128280237060958529493092783742762899649083715761270770021306609212500769128593369499152904303800418058364230526759562510843654591694173909493555239913139107716341753825334261976187313820538756888813634725592365700293731607543724041137664528444678106538147206617472262398657182775301150672317951477062409375559364418340334589810365552117301324044850848925347472141394516880046671781409426895704655156876981953336854718488076324676541935900207922389681287007617402307157570860116234173914862055533794255375074257379322531833627495879095914155469725068886110854133211227894501083520194456315657163241990558067918925928950154662516759773499126842694717043016717062131676839849026909212705988742874480864952323193374697275335655190698605794638723155096969617179216885360407273535426595705229687948893856729396656002977281275745867236526384583917374584092396892899968555881824222049822774231706588929505244660053152585063483881094174177973237959497756656668724066006934830377042013680021677276155964863792247901793183346023497059258552687769309894243339752635041544685563152778815562862419128091763617389572738819384951601167134142912476538952097826751829637875930195652681025315531021589110246666631276377233451025109810939221665382400",
            "decimal": 0.3914999714937497
          },
          {
            "R": 4096,
            "beta": "317/200",
            "threshold": 8213,
            "tail_mass": "225673643667303781685981046864103311957692319419367761843170476938219825877876212091695474460774147772402574655934421723760159991522667163411585435048407882897114059690622616113628259917633941303216617749698382680773255775267175723181315141405077485469231053079468775566232895749284048564954426963094721595861413952879472267364753799810663488604158714821515775319241586119212998525574254831353811274231312006905343074094929696496811379237465377595845306485983985041846274478956332942641194981235568235215574098493090558224984690319936317643561166303951303713807729626699010169410120869372563231922883978988255303680323947587252317700487696595908508955930030402487359048727894709620869996562809074870775613201471547157912013317156351051212207137705916535434767870438532028786109885916914206892307293009115599972467204634681871269059684682287103994885896438736671425158470336755730526311954920180227075646176672929581383396977473737302476408564130926689200513677275150075860255466366077668726384567721767157218876903591209063811184432392115571025024067395353088252564010320583255702549239270878663879363582139745007734823138513738127561346559910016615488435815660887725954850356874477201019713178990920759773381783656426303822011175761806309105011324283386728904193426405303333804869874992231242569982683122765232016610732330476270075519423851183410871542650682496385054199341629449838922707912725307966452115097676916418483867149761025177085228926048718255693709781563711537374167623782347749188330499719879390442396651021412992447318953012029236694779009586401213147476397425567123995951796787526114631704661967707636507435998196859609459136588316444202845467342560332723316730929269043611750462357788645090732008408913473073403120919295229893750773844645775528887811319783778908516864179394379682827387932686771858373686313996214858863069633362181170629812183090816613289831215972201031882304278849284496640857711732484485508837352151011402014205127449205827936944330408399600401743345549786754505509947950458394209432975514392743034590037640384929248444946061517857877845890030310554095513106779717249179463060294785402518742662746012187963272338875237296483086176009339032984358770548699120350435889655812031945144070822354161001495002717066513591796878196492451499477287756389032992727091936132386113910566368158768034175995881705867475287011932627856665541541647857351112818607838058509811701562215214790762679514542001805307459699848885773216123122164612826663551/558463045437140955885047933303696825573511250942071138525098386529137321906749079150727288076903417458666133399632396939832253859930718240568821639719708057128400025007202810643768230516760681041764788026158918756747205909815974174782100763597765786121164929298329557606405160755213586348442063512476611047603456834660083534802434719930654727601882130070298237872091606401417572495024173084476168035507172048219046472097229115446231171296514343942823164705708056188112579810719869507337091849812428403899260785885326012454414145476119145728917893990884197974270596034398132089369598413292093704015385659167371003644167855158143470914328080786596610934184156273492464806090822981248832721672278018778943199230110167906020444767952074399060687301498590634433243221712637629948678076803256304839739915173691775722813936566787206969386345838288976418086470287885835423194913234061700690186689691971794457274659202519535269367019102598874820500619493600265485812615649829230393129182561703659182075884244092283602226748122143004919687043233038137017681217732284734032892742666689811289879212436436835448030185301153315884653330160770903199746114931453867268279009102760415271465461017896403439568564623388127038239278487472728552507378138869697294202142724200508702172162446207348614069152517372846377913138509932342251677878479842212449133587388787824374527348533070651545014361509075473144544658085900672726741597702287912043381403411134875942078512757096254861498339988925340804312245836035876372285126374210491805792650067361678414376649307695689547950470010153891616257533144468866536991379874973916200780130934875729288150034209390672443086331965581391671231031263988463022862521849706854118477839990713648231979875245539664415409273192567821732404714984935012908583191647550871702802663229827332787721679884172196628240781418842613037942766761118153371988566751326760115528482988515599386335995551385003196039802160847310988009435506662156916318524111036341634360562881034121229095222211091495562602351586417652270277344555952176891963443124499918835023720419314220078556465645240712975342048468274271081453442335486646183840575402643920030210195464868569502035948887722766340727172275647006522428786576088115947621691262662069809610797664860385965853964709308181049964871062361890636974265840656348171979688174243096185981046798343777121106134437363712417504056653954186323760973248222131787327085684360501966633872112174492967152102700882942559490900723566485962752",
            "partial_mass": "66666867504039750143443594662210067732020903792625803528435431404519724295050728342464960082266229474037040278350746472071993478046062772681673155920490218492186521166913062956038846526858317587689401845913175276214216014858454406232042417124984853319628238974351391567193859873378355068637194450040976091608532025277163327552296824627853047788667631753445399561630935437308120226796512511537124855649503390818765339920261865775062227136375267705504173888957160343783788078944286004325250740853314212656451139104779674225682374641850930267915107906344583381952311687858041305867194063795673284985540944964220012322494963764386116468365289978345003854847477474805033104223159828732283593239939882939211021186521532374325031700561736363307525323057642284238187510785093690290910196329541730389474434897234851504440805614091271524491188317624046312415010365755876067741672436563598941650327523902437616825365677194295423274933197109148213942344331870350889839035527503920003809785510626731393628747876354382931816297390352903278145099808731237004274877685850855802700751033475785242737114521963271715433156444436986181526324704717137756647111613255648429442458902962078206027345046762713414109119576504358197824876575028711819313913380067187074288870415558745323744406712538599215619154729413871281812900790816068843573852174217978228433193724966908570656405776070285735444436737365075680678319421737872129158852536700960180696854558047695061093386435697036903267847665170258947433562706699249874081836974992780172021229347633414594305503474134903310531698998638724128057828188186919304329794570392749781907485911186430321630650727825594548979678145262828254559500413039215651505728250612655142456108327143071314521881310584468169243419461392581828745701288175378593766859576129539013490585323693895169255336617760442060827794386960910743174556463403499512634475748980535764877420593548774773492892090322194454562953477123385285574753009222659964432801335689799202760485812362241384409261083215802852439206641676333047625754820507981674539496790851134272195287597548781648675979143897087938302626740237930384976805869810795591738569484082681030915552191949990867288177361314597478374971407276841477821032180757573719052543469699841041489454457269448239257579719337571725776593363547556685530515829692286632019690344714635164677813471939186998086510118200871995639305629011734209221958532552506842029113215150007569180539039111459958469509162837982531593728814917129142646421/28739904475808866442234279267641497886076822751606335966347875716755729428626074485794303062657642120966605890078582227516117364266684587455272983634075475889970286286933174642754922562968796548111820403796203356519103084133904570969723860546650021768260450174015284858319625585365179187456699693510827596037292897353694548909770296774431318919211859118742723066492514294432951824525181507359854797527287841531472679070303653353651671652846869425157537113667500841580743638509171284521335089320972096735665708193623589915935287961564781537074437119505878038250900548420213872649182958344044372242891784484900830275037988246075958371928608857480228090200452142224605970083448977672518053939059607541411364390379544515863577138870733628761660620253371220524520779297386614031233845527487577587815115384626113008135312210568286638662044822702946448915774977190324805466168222307900271768732518273098472257497149209661583799800220567494595450013130689403662563631732879336769106410557581674560657580192911599144879594025235784390679394462380225126272419667547703125167742769484524413505408970010130644244253411060602518713972003398672605916934439659944644293808505950807870907791287633493662008797256931111487705388869161565293133410947471581797002877769944168679085534909887945678051533761425300106723354890567393163126972821268879858163537240995493411874113673883148405135301579160796536701129466745663370199939471753991673532515473045528553169215462762066015809858321680070351141918951336996287808723316032807434555604254091600375399858314997289423361401062897544647301653299447229044159918886815845162482647488236042218491421135500767480602330358778732368880726946423006278314062530690538980072165840522101122138264329823584979977999721672521525903877644912218101807962500162086735005482056464989113588126951039211668980841213767187973465129634444042967905961616440153392445384555796484033419316171063150726976198318702604741720435574761601250306042047064207731358280467265218463752312873038296090390423518516018429959147844210688903302668691794577073047408212078958050792712113268200191493540169298564675529297776189981529235895611658562734554692184110798757998525019634432862809672103235484073160491429171934666954481286604746767577095674827877612767759658852772267283817177046798796905288155824777317800504702666985337471049620859766630094924443482830050285802515554117313686549085786631457105320147031402332457895643572779844322065085244188431467800478486540283858124800",
            "tv": "23360793509465321230316486437812253518709523783823678494765192201675315027070510586222686629039711618422609077018751848862158454083562643339500777214198361784169837635991158889407266345076190043808949185579532387971015782699090970120900945763367569898559862616153026508288908514741817408685208784076606172437253095150674009773621878494768245660160370986511401973856202122194614113698323203540165275111556795092369966581061162743484435662288874524463386517847815981119595376904469140129995494925377489034875866365610905053757914000463147353999363257646877101507565195203711704298271078607762417215633915427294617155942332232946717032259426752090573291998793334125621496298764882645192611582707003796953002031134502055976744034069440904672631470294496743978099858086456096443392180400657478205169677002757692830175068648252814143416950422559648271298460911688483658569918904283710762303958615207354746994533465415665754732683772878630153812236151839370187742548304599829397924413446749797516450389128515593422616537896905898699322447903575957621759151892038418320000552264312983163670354680999113023214363004622128893469724180935931054764888901964971446006141244702793350315027671399091341782197186793527916070969835987734744519128092044048738781868292698696563111597226190922830297470193034228384079093461992243642996807329462706053979703087332986381094840133048081003174356110685854822481068556095798191342264133470024292813420098269611741619373986435720541081614962775350502131069803211540584957080357618571821627717765074199076828914245711378993431192959677622311460123861402870075891998273496910848032017304848681348171111415867426492679592708760545234378845233848323978677542351517539049701250392050582106221009250040385016354707457384321977955889362742797067965513807897703237125226834813916645347413645021514407233319456834336169967791126729303986098687896120260994385632745125888756033153684743251205669405887020212441568233976161293872240928345380889438815516178909253354118252362878233313184489806084282890101140514459889040184258617718321111440586648576823085374640189657507956157291768782873732566189092580409145425065702101469808181636583117698722256221020483849164871876401539410645024256007185968535392058576330201703161852063568609807914208847812660714035253029053436334147496969185810414038284424132170470246920003068454783890088723402123891292141785363741331705299128797277136053441517431282354387150112313758731187228625272244173332659806422609442631279517/57479808951617732884468558535282995772153645503212671932695751433511458857252148971588606125315284241933211780157164455032234728533369174910545967268150951779940572573866349285509845125937593096223640807592406713038206168267809141939447721093300043536520900348030569716639251170730358374913399387021655192074585794707389097819540593548862637838423718237485446132985028588865903649050363014719709595054575683062945358140607306707303343305693738850315074227335001683161487277018342569042670178641944193471331416387247179831870575923129563074148874239011756076501801096840427745298365916688088744485783568969801660550075976492151916743857217714960456180400904284449211940166897955345036107878119215082822728780759089031727154277741467257523321240506742441049041558594773228062467691054975155175630230769252226016270624421136573277324089645405892897831549954380649610932336444615800543537465036546196944514994298419323167599600441134989190900026261378807325127263465758673538212821115163349121315160385823198289759188050471568781358788924760450252544839335095406250335485538969048827010817940020261288488506822121205037427944006797345211833868879319889288587617011901615741815582575266987324017594513862222975410777738323130586266821894943163594005755539888337358171069819775891356103067522850600213446709781134786326253945642537759716327074481990986823748227347766296810270603158321593073402258933491326740399878943507983347065030946091057106338430925524132031619716643360140702283837902673992575617446632065614869111208508183200750799716629994578846722802125795089294603306598894458088319837773631690324965294976472084436982842271001534961204660717557464737761453892846012556628125061381077960144331681044202244276528659647169959955999443345043051807755289824436203615925000324173470010964112929978227176253902078423337961682427534375946930259268888085935811923232880306784890769111592968066838632342126301453952396637405209483440871149523202500612084094128415462716560934530436927504625746076592180780847037032036859918295688421377806605337383589154146094816424157916101585424226536400382987080338597129351058595552379963058471791223317125469109384368221597515997050039268865725619344206470968146320982858343869333908962573209493535154191349655755225535519317705544534567634354093597593810576311649554635601009405333970674942099241719533260189848886965660100571605031108234627373098171573262914210640294062804664915791287145559688644130170488376862935600956973080567716249600",
            "decimal": 0.406417382652206
          }
        ],
        "cycle_examples": [
          {
            "word": [
              1,
              2,
              3,
              1,
              2,
              3
            ],
            "D": 3367,
            "numerators": [
              2093,
              4823,
              4459,
              2093,
              4823,
              4459
            ],
            "g": 91,
            "h": 182,
            "delta": 1,
            "reduced_denominator": 37,
            "odd_difference_factor": 1
          },
          {
            "word": [
              1,
              2,
              4,
              1,
              2,
              4
            ],
            "D": 15655,
            "numerators": [
              3565,
              13175,
              13795,
              3565,
              13175,
              13795
            ],
            "g": 155,
            "h": 310,
            "delta": 1,
            "reduced_denominator": 101,
            "odd_difference_factor": 1
          },
          {
            "word": [
              1,
              3,
              2,
              1,
              3,
              2
            ],
            "D": 3367,
            "numerators": [
              2821,
              5915,
              2639,
              2821,
              5915,
              2639
            ],
            "g": 91,
            "h": 182,
            "delta": 1,
            "reduced_denominator": 37,
            "odd_difference_factor": 1
          },
          {
            "word": [
              1,
              3,
              4,
              1,
              3,
              4
            ],
            "D": 64807,
            "numerators": [
              8773,
              45563,
              25187,
              8773,
              45563,
              25187
            ],
            "g": 283,
            "h": 566,
            "delta": 1,
            "reduced_denominator": 229,
            "odd_difference_factor": 1
          }
        ],
        "scope": "Exact sharp TV constraints and cyclic gcd identities; universal Collatz OPEN."
      },
      "sha256": "01864b4bc6ba68c0588da3cc658cdad8b50e6e00b5ccc1fe4cc57dad25379b81"
    }
  ],
  "pin": "01864b4bc6ba68c0588da3cc658cdad8b50e6e00b5ccc1fe4cc57dad25379b81"
}
"""

# ========================================================================
# COLLATZ_CHI_RESULTS.txt
FILES['COLLATZ_CHI_RESULTS.txt'] = r"""{
  "small_seed_convergence": 15,
  "sharp_bound_certificates": 26,
  "distribution_controls": 56,
  "finite_obstruction_witnesses": 9,
  "non_descent_block_checks": 18301,
  "random_seed_controls": 4096,
  "cycle_words": 21844,
  "nonpositive_denominators": 451,
  "positive_denominators": 21393,
  "global_cycle_certificates": 21393,
  "psi_local_exclusions": 16634,
  "trivial_words": 7,
  "global_exclusions": 21386,
  "additional_global_exclusions": 4752,
  "unit_valuation_gap_words": 20708,
  "larger_global_certificates": 1024,
  "malformed_cycle_rejections": 20,
  "malformed_bound_rejections": 26
}
R | beta | threshold | TV lower bound
1 8/5 4 0.091666666667
1 317/200 4 0.096666666667
2 8/5 6 0.137500000000
2 317/200 6 0.145000000000
4 8/5 10 0.187239583333
4 317/200 10 0.197239583333
8 8/5 19 0.235057761452
8 317/200 18 0.246529418945
16 8/5 35 0.276778316240
16 317/200 35 0.289409895188
32 8/5 68 0.309505773863
32 317/200 67 0.323128698417
64 8/5 132 0.334558554518
64 317/200 132 0.348676201577
128 8/5 262 0.353059245885
128 317/200 261 0.367479153043
256 8/5 519 0.366502219652
256 317/200 518 0.381110148780
512 8/5 1034 0.376167317396
512 317/200 1032 0.390907300142
1024 8/5 2061 0.383079429946
1024 317/200 2059 0.397903739095
2048 8/5 4114 0.388002003158
2048 317/200 4111 0.402882073119
4096 8/5 8216 0.391499971494
4096 317/200 8213 0.406417382652
PIN 01864b4bc6ba68c0588da3cc658cdad8b50e6e00b5ccc1fe4cc57dad25379b81
Altered ledger rejected
elapsed_seconds 4.060163903000102
PASS 01864b4bc6ba68c0588da3cc658cdad8b50e6e00b5ccc1fe4cc57dad25379b81
elapsed_seconds 3.722126462000233
"""

# ========================================================================
# COLLATZ_COLLECTIVE_EVIDENCE.json
FILES['COLLATZ_COLLECTIVE_EVIDENCE.json'] = r"""{"EOO_family_checks":11111,"barrier_examples":[{"J":4,"K":1,"last":"80","n":"15"},{"J":4,"K":4,"last":"6155","n":"1215"},{"J":4,"K":8,"last":"498230","n":"98415"},{"J":4,"K":12,"last":"40356305","n":"7971615"},{"J":8,"K":1,"last":"6560","n":"255"},{"J":8,"K":4,"last":"164024","n":"6399"},{"J":8,"K":8,"last":"26736074","n":"1043199"},{"J":8,"K":12,"last":"3255240149","n":"127014399"},{"J":16,"K":1,"last":"43046720","n":"65535"},{"J":16,"K":4,"last":"2496709817","n":"3801087"},{"J":16,"K":8,"last":"270979108694","n":"412549119"},{"J":16,"K":12,"last":"12415449177377","n":"18901762047"},{"J":32,"K":1,"last":"1853020188851840","n":"4294967295"},{"J":32,"K":4,"last":"79679868120629162","n":"184683593727"},{"J":32,"K":8,"last":"9535641891831573785","n":"22101901705215"},{"J":32,"K":12,"last":"143269961941457790596","n":"332073986424831"},{"J":64,"K":1,"last":"3433683820292512484657849089280","n":"18446744073709551615"},{"J":64,"K":4,"last":"230056815959598336472075888981826","n":"1235931852938539958271"},{"J":64,"K":8,"last":"3845725878727613982816790979994719","n":"20660353362554697809919"},{"J":64,"K":12,"last":"927510107221233764868262853845673000","n":"4982852955934497792065535"},{"J":128,"K":1,"last":"11790184577738583171520872861412518665678211592275841109096960","n":"340282366920938463463374607431768211455"},{"J":128,"K":4,"last":"400866275643111827831709677288025634633059194137378597709296673","n":"11569600475311907757754736652680119189503"},{"J":128,"K":8,"last":"14725940537595490381229570203904235813432086278752525545262104288","n":"425012676284252140865754884682278496108543"},{"J":128,"K":12,"last":"1175056955755738153206456272859817260296153280132579428297039521103","n":"33913901816808411022613766875079747026550783"}],"counts":{"additional":1182,"collective":98052,"forward":94480,"single_bridge":96870,"unresolved":1947,"verified_join_witnesses":98052},"first_unresolved":[27,111,127,159,303,327,447,495,511,559],"forward_horizon":12,"inverse_horizon":8,"limit":100000,"sample_new_witnesses":[{"inverse_word":"EOO","j":0,"k":3,"m":27,"n":31},{"inverse_word":"OEOOOO","j":8,"k":6,"m":47,"n":63},{"inverse_word":"EOEOOO","j":0,"k":6,"m":71,"n":91},{"inverse_word":"EOO","j":0,"k":3,"m":91,"n":103},{"inverse_word":"OEOOO","j":7,"k":5,"m":167,"n":223},{"inverse_word":"OEOOOOOO","j":10,"k":8,"m":191,"n":255},{"inverse_word":"EOO","j":0,"k":3,"m":251,"n":283},{"inverse_word":"EOO","j":0,"k":3,"m":283,"n":319},{"inverse_word":"EOEOOO","j":0,"k":6,"m":327,"n":415},{"inverse_word":"EOO","j":0,"k":3,"m":603,"n":679}],"seconds":2.1647,"source_sha256":"1e0f2535f108c8e3a10545aa02e251656127d6290e6b83d26358703c92f6f329","status":"OPEN","symbolic_state_checks":17116}
"""

# ========================================================================
# COLLATZ_COLLECTIVE_RESULTS.txt
FILES['COLLATZ_COLLECTIVE_RESULTS.txt'] = r"""{
  "status": "OPEN",
  "limit": 100000,
  "forward_horizon": 12,
  "inverse_horizon": 8,
  "counts": {
    "forward": 94480,
    "single_bridge": 96870,
    "collective": 98052,
    "additional": 1182,
    "unresolved": 1947,
    "verified_join_witnesses": 98052
  },
  "sample_new_witnesses": [
    {
      "n": 31,
      "m": 27,
      "j": 0,
      "k": 3,
      "inverse_word": "EOO"
    },
    {
      "n": 63,
      "m": 47,
      "j": 8,
      "k": 6,
      "inverse_word": "OEOOOO"
    },
    {
      "n": 91,
      "m": 71,
      "j": 0,
      "k": 6,
      "inverse_word": "EOEOOO"
    },
    {
      "n": 103,
      "m": 91,
      "j": 0,
      "k": 3,
      "inverse_word": "EOO"
    },
    {
      "n": 223,
      "m": 167,
      "j": 7,
      "k": 5,
      "inverse_word": "OEOOO"
    },
    {
      "n": 255,
      "m": 191,
      "j": 10,
      "k": 8,
      "inverse_word": "OEOOOOOO"
    },
    {
      "n": 283,
      "m": 251,
      "j": 0,
      "k": 3,
      "inverse_word": "EOO"
    },
    {
      "n": 319,
      "m": 283,
      "j": 0,
      "k": 3,
      "inverse_word": "EOO"
    },
    {
      "n": 415,
      "m": 327,
      "j": 0,
      "k": 6,
      "inverse_word": "EOEOOO"
    },
    {
      "n": 679,
      "m": 603,
      "j": 0,
      "k": 3,
      "inverse_word": "EOO"
    }
  ],
  "first_unresolved": [
    27,
    111,
    127,
    159,
    303,
    327,
    447,
    495,
    511,
    559
  ],
  "EOO_family_checks": 11111,
  "barrier_examples": [
    {
      "J": 4,
      "K": 1,
      "n": "15",
      "last": "80"
    },
    {
      "J": 4,
      "K": 4,
      "n": "1215",
      "last": "6155"
    },
    {
      "J": 4,
      "K": 8,
      "n": "98415",
      "last": "498230"
    },
    {
      "J": 4,
      "K": 12,
      "n": "7971615",
      "last": "40356305"
    },
    {
      "J": 8,
      "K": 1,
      "n": "255",
      "last": "6560"
    },
    {
      "J": 8,
      "K": 4,
      "n": "6399",
      "last": "164024"
    },
    {
      "J": 8,
      "K": 8,
      "n": "1043199",
      "last": "26736074"
    },
    {
      "J": 8,
      "K": 12,
      "n": "127014399",
      "last": "3255240149"
    },
    {
      "J": 16,
      "K": 1,
      "n": "65535",
      "last": "43046720"
    },
    {
      "J": 16,
      "K": 4,
      "n": "3801087",
      "last": "2496709817"
    },
    {
      "J": 16,
      "K": 8,
      "n": "412549119",
      "last": "270979108694"
    },
    {
      "J": 16,
      "K": 12,
      "n": "18901762047",
      "last": "12415449177377"
    },
    {
      "J": 32,
      "K": 1,
      "n": "4294967295",
      "last": "1853020188851840"
    },
    {
      "J": 32,
      "K": 4,
      "n": "184683593727",
      "last": "79679868120629162"
    },
    {
      "J": 32,
      "K": 8,
      "n": "22101901705215",
      "last": "9535641891831573785"
    },
    {
      "J": 32,
      "K": 12,
      "n": "332073986424831",
      "last": "143269961941457790596"
    },
    {
      "J": 64,
      "K": 1,
      "n": "18446744073709551615",
      "last": "3433683820292512484657849089280"
    },
    {
      "J": 64,
      "K": 4,
      "n": "1235931852938539958271",
      "last": "230056815959598336472075888981826"
    },
    {
      "J": 64,
      "K": 8,
      "n": "20660353362554697809919",
      "last": "3845725878727613982816790979994719"
    },
    {
      "J": 64,
      "K": 12,
      "n": "4982852955934497792065535",
      "last": "927510107221233764868262853845673000"
    },
    {
      "J": 128,
      "K": 1,
      "n": "340282366920938463463374607431768211455",
      "last": "11790184577738583171520872861412518665678211592275841109096960"
    },
    {
      "J": 128,
      "K": 4,
      "n": "11569600475311907757754736652680119189503",
      "last": "400866275643111827831709677288025634633059194137378597709296673"
    },
    {
      "J": 128,
      "K": 8,
      "n": "425012676284252140865754884682278496108543",
      "last": "14725940537595490381229570203904235813432086278752525545262104288"
    },
    {
      "J": 128,
      "K": 12,
      "n": "33913901816808411022613766875079747026550783",
      "last": "1175056955755738153206456272859817260296153280132579428297039521103"
    }
  ],
  "symbolic_state_checks": 17116,
  "seconds": 2.1647,
  "source_sha256": "1e0f2535f108c8e3a10545aa02e251656127d6290e6b83d26358703c92f6f329"
}
Evidence SHA-256: c944de36c670770122ee2775173456cd4b51bc8ba7537308cb66788f3432c20e
"""

# ========================================================================
# COLLATZ_CRITICAL_MASS_EVIDENCE.json
FILES['COLLATZ_CRITICAL_MASS_EVIDENCE.json'] = r"""{
  "GI": {
    "high_mass_alone_not_enough": {
      "claim": {
        "axioms": [
          "HighMassFinite",
          "(implies Counterexample (not TotalMassFinite))"
        ],
        "goal": "(not Counterexample)",
        "kind": "logic"
      },
      "evidence": {
        "axioms": [
          "HighMassFinite",
          "(implies Counterexample (not TotalMassFinite))"
        ],
        "evidence": {
          "functions": {},
          "predicates": {
            "Counterexample": [
              1
            ],
            "HighMassFinite": [
              1
            ],
            "TotalMassFinite": [
              0
            ]
          },
          "size": 1
        },
        "goal": "(not Counterexample)",
        "kind": "countermodel"
      },
      "schema": "agent-gi11-v1",
      "scope": "Classical first-order consequence of exactly the supplied axioms.",
      "sha256": "0184b0771c6ae3b9802d7eef632a9371fb4c47ff76c40d90e078ce207bc808b6",
      "verdict": "DISPROVED"
    },
    "non_descent_not_all_survivors": {
      "claim": {
        "axioms": [
          "(implies NoDescent Survivor)"
        ],
        "goal": "(implies Survivor NoDescent)",
        "kind": "logic"
      },
      "evidence": {
        "axioms": [
          "(implies NoDescent Survivor)"
        ],
        "evidence": {
          "functions": {},
          "predicates": {
            "NoDescent": [
              0
            ],
            "Survivor": [
              1
            ]
          },
          "size": 1
        },
        "goal": "(implies Survivor NoDescent)",
        "kind": "countermodel"
      },
      "schema": "agent-gi11-v1",
      "scope": "Classical first-order consequence of exactly the supplied axioms.",
      "sha256": "a643dbf3f4b29a97d712be6b945be7b6cc180dd9978e427927e2a13827332038",
      "verdict": "DISPROVED"
    },
    "split_mass_closure": {
      "claim": {
        "axioms": [
          "(implies (and HighMassFinite LowMassFinite) TotalMassFinite)",
          "(implies Counterexample (not TotalMassFinite))",
          "HighMassFinite",
          "LowMassFinite"
        ],
        "goal": "(not Counterexample)",
        "kind": "logic"
      },
      "evidence": {
        "axioms": [
          "(implies (and HighMassFinite LowMassFinite) TotalMassFinite)",
          "(implies Counterexample (not TotalMassFinite))",
          "HighMassFinite",
          "LowMassFinite"
        ],
        "evidence": [
          {
            "children": [
              1,
              8
            ],
            "index": 0,
            "term": null
          },
          {
            "children": [
              2,
              4
            ],
            "index": 1,
            "term": null
          },
          {
            "children": [
              3
            ],
            "index": 4,
            "term": null
          },
          {
            "close": true
          },
          {
            "children": [
              5
            ],
            "index": 4,
            "term": null
          },
          {
            "children": [
              6,
              7
            ],
            "index": 5,
            "term": null
          },
          {
            "close": true
          },
          {
            "close": true
          },
          {
            "children": [
              9,
              11
            ],
            "index": 1,
            "term": null
          },
          {
            "children": [
              10
            ],
            "index": 4,
            "term": null
          },
          {
            "close": true
          },
          {
            "children": [
              12
            ],
            "index": 4,
            "term": null
          },
          {
            "children": [
              13
            ],
            "index": 6,
            "term": null
          },
          {
            "close": true
          }
        ],
        "goal": "(not Counterexample)",
        "kind": "tableau"
      },
      "schema": "agent-gi11-v1",
      "scope": "Classical first-order consequence of exactly the supplied axioms.",
      "sha256": "3a7c8da4b4cdfcca08520db0cb6a1f09b932165d194c441e83051d3859459efb",
      "verdict": "PROVED"
    }
  },
  "agent_gi_sha256": "d27a5eb1e6ce177bcdab1807fb70ca68a733eb82657d8137883db8e1187ac0ce",
  "counts": {
    "memoized_operations": 1763304,
    "parity_bijection_checks": 32766,
    "prefix_operations": 18874370,
    "starts": 1048575
  },
  "early_peak_weighted_mass_upper": 50,
  "range": [
    1,
    1048575
  ],
  "scope": "early high excursions only; low-excursion infinite survivor mass unproved",
  "shells": [
    {
      "coefficient_survivors": 1,
      "critical_odd_count": 1,
      "critical_word_survivors": 1,
      "early_peak_threshold": 12,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          0,
          0
        ]
      },
      "j": 1,
      "no_descent": 1,
      "rare": 0,
      "rare_upper": 1,
      "rotation_lower": 1,
      "starts": 2
    },
    {
      "coefficient_survivors": 1,
      "critical_odd_count": 2,
      "critical_word_survivors": 1,
      "early_peak_threshold": 24,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          0,
          0
        ]
      },
      "j": 2,
      "no_descent": 1,
      "rare": 0,
      "rare_upper": 2,
      "rotation_lower": 1,
      "starts": 4
    },
    {
      "coefficient_survivors": 2,
      "critical_odd_count": 2,
      "critical_word_survivors": 1,
      "early_peak_threshold": 48,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          0,
          0
        ]
      },
      "j": 3,
      "no_descent": 2,
      "rare": 1,
      "rare_upper": 4,
      "rotation_lower": 1,
      "starts": 8
    },
    {
      "coefficient_survivors": 3,
      "critical_odd_count": 3,
      "critical_word_survivors": 2,
      "early_peak_threshold": 96,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          1,
          1
        ],
        "32": [
          0,
          0
        ],
        "8": [
          1,
          1
        ]
      },
      "j": 4,
      "no_descent": 3,
      "rare": 1,
      "rare_upper": 8,
      "rotation_lower": 1,
      "starts": 16
    },
    {
      "coefficient_survivors": 4,
      "critical_odd_count": 4,
      "critical_word_survivors": 3,
      "early_peak_threshold": 192,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          2,
          4
        ]
      },
      "j": 5,
      "no_descent": 4,
      "rare": 2,
      "rare_upper": 16,
      "rotation_lower": 1,
      "starts": 32
    },
    {
      "coefficient_survivors": 8,
      "critical_odd_count": 4,
      "critical_word_survivors": 3,
      "early_peak_threshold": 768,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          0,
          17
        ]
      },
      "j": 6,
      "no_descent": 8,
      "rare": 1,
      "rare_upper": 16,
      "rotation_lower": 3,
      "starts": 64
    },
    {
      "coefficient_survivors": 13,
      "critical_odd_count": 5,
      "critical_word_survivors": 7,
      "early_peak_threshold": 1536,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          0,
          37
        ]
      },
      "j": 7,
      "no_descent": 13,
      "rare": 3,
      "rare_upper": 32,
      "rotation_lower": 3,
      "starts": 128
    },
    {
      "coefficient_survivors": 19,
      "critical_odd_count": 6,
      "critical_word_survivors": 12,
      "early_peak_threshold": 3072,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          1,
          61
        ]
      },
      "j": 8,
      "no_descent": 19,
      "rare": 10,
      "rare_upper": 64,
      "rotation_lower": 4,
      "starts": 256
    },
    {
      "coefficient_survivors": 38,
      "critical_odd_count": 6,
      "critical_word_survivors": 12,
      "early_peak_threshold": 6144,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          8,
          110
        ]
      },
      "j": 9,
      "no_descent": 38,
      "rare": 20,
      "rare_upper": 128,
      "rotation_lower": 10,
      "starts": 512
    },
    {
      "coefficient_survivors": 64,
      "critical_odd_count": 7,
      "critical_word_survivors": 30,
      "early_peak_threshold": 12288,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          24,
          170
        ]
      },
      "j": 10,
      "no_descent": 64,
      "rare": 46,
      "rare_upper": 256,
      "rotation_lower": 12,
      "starts": 1024
    },
    {
      "coefficient_survivors": 128,
      "critical_odd_count": 7,
      "critical_word_survivors": 30,
      "early_peak_threshold": 49152,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          15,
          294
        ]
      },
      "j": 11,
      "no_descent": 128,
      "rare": 27,
      "rare_upper": 256,
      "rotation_lower": 30,
      "starts": 2048
    },
    {
      "coefficient_survivors": 226,
      "critical_odd_count": 8,
      "critical_word_survivors": 85,
      "early_peak_threshold": 98304,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          33,
          507
        ]
      },
      "j": 12,
      "no_descent": 226,
      "rare": 66,
      "rare_upper": 512,
      "rotation_lower": 42,
      "starts": 4096
    },
    {
      "coefficient_survivors": 367,
      "critical_odd_count": 9,
      "critical_word_survivors": 173,
      "early_peak_threshold": 196608,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          55,
          789
        ]
      },
      "j": 13,
      "no_descent": 367,
      "rare": 160,
      "rare_upper": 1024,
      "rotation_lower": 55,
      "starts": 8192
    },
    {
      "coefficient_survivors": 734,
      "critical_odd_count": 9,
      "critical_word_survivors": 173,
      "early_peak_threshold": 393216,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          109,
          1400
        ]
      },
      "j": 14,
      "no_descent": 734,
      "rare": 327,
      "rare_upper": 2048,
      "rotation_lower": 143,
      "starts": 16384
    },
    {
      "coefficient_survivors": 1295,
      "critical_odd_count": 10,
      "critical_word_survivors": 476,
      "early_peak_threshold": 786432,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          254,
          2263
        ]
      },
      "j": 15,
      "no_descent": 1295,
      "rare": 767,
      "rare_upper": 4096,
      "rotation_lower": 201,
      "starts": 32768
    },
    {
      "coefficient_survivors": 2114,
      "critical_odd_count": 11,
      "critical_word_survivors": 961,
      "early_peak_threshold": 3145728,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          188,
          4293
        ]
      },
      "j": 16,
      "no_descent": 2114,
      "rare": 505,
      "rare_upper": 4096,
      "rotation_lower": 273,
      "starts": 65536
    },
    {
      "coefficient_survivors": 4228,
      "critical_odd_count": 11,
      "critical_word_survivors": 961,
      "early_peak_threshold": 6291456,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          1
        ],
        "32": [
          0,
          0
        ],
        "8": [
          431,
          8312
        ]
      },
      "j": 17,
      "no_descent": 4228,
      "rare": 1235,
      "rare_upper": 8192,
      "rotation_lower": 728,
      "starts": 131072
    },
    {
      "coefficient_survivors": 7495,
      "critical_odd_count": 12,
      "critical_word_survivors": 2652,
      "early_peak_threshold": 12582912,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          0,
          1
        ],
        "32": [
          0,
          0
        ],
        "8": [
          822,
          14589
        ]
      },
      "j": 18,
      "no_descent": 7495,
      "rare": 2602,
      "rare_upper": 16384,
      "rotation_lower": 1032,
      "starts": 262144
    },
    {
      "coefficient_survivors": 14990,
      "critical_odd_count": 12,
      "critical_word_survivors": 2652,
      "early_peak_threshold": 25165824,
      "hitting_time_survivors_high_and_low_peak": {
        "16": [
          5,
          0
        ],
        "32": [
          0,
          0
        ],
        "8": [
          1514,
          27840
        ]
      },
      "j": 19,
      "no_descent": 14990,
      "rare": 5679,
      "rare_upper": 32768,
      "rotation_lower": 2652,
      "starts": 524288
    }
  ],
  "status": "OPEN"
}
"""

# ========================================================================
# COLLATZ_CRITICAL_MASS_RESULTS.txt
FILES['COLLATZ_CRITICAL_MASS_RESULTS.txt'] = r"""OPEN {'starts': 1048575, 'memoized_operations': 1763304, 'prefix_operations': 18874370, 'parity_bijection_checks': 32766}
j starts high_peak high_upper no_descent critical_rotation_lower 16j_high_low
1 2 0 1 1 1 [0, 0]
2 4 0 2 1 1 [0, 0]
3 8 1 4 2 1 [0, 0]
4 16 1 8 3 1 [1, 1]
5 32 2 16 4 1 [0, 0]
6 64 1 16 8 3 [0, 0]
7 128 3 32 13 3 [0, 0]
8 256 10 64 19 4 [0, 0]
9 512 20 128 38 10 [0, 0]
10 1024 46 256 64 12 [0, 0]
11 2048 27 256 128 30 [0, 0]
12 4096 66 512 226 42 [0, 0]
13 8192 160 1024 367 55 [0, 0]
14 16384 327 2048 734 143 [0, 0]
15 32768 767 4096 1295 201 [0, 0]
16 65536 505 4096 2114 273 [0, 0]
17 131072 1235 8192 4228 728 [0, 1]
18 262144 2602 16384 7495 1032 [0, 1]
19 524288 5679 32768 14990 2652 [5, 0]
GI {'split_mass_closure': 'PROVED', 'high_mass_alone_not_enough': 'DISPROVED', 'non_descent_not_all_survivors': 'DISPROVED'}
seconds 7.977576543000396
"""

# ========================================================================
# COLLATZ_DUAL_EVIDENCE.json
FILES['COLLATZ_DUAL_EVIDENCE.json'] = r"""{
  "rows": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "seed": 20261203,
        "counts": {
          "seeds": 4480,
          "odd_steps": 286720,
          "strict_records": 11699,
          "canonical_shadow_checks": 11699,
          "joint_shadow_checks": 11699,
          "exact_even_denominator_checks": 7221,
          "cluster_words": 7695,
          "positive_cluster_candidates": 7283,
          "cluster_integral": 0,
          "cluster_divisibility_excluded": 7283,
          "cluster_height_excluded": 7269,
          "single_valuation_words": 11560,
          "positive_single_valuation_candidates": 11098,
          "single_valuation_integral": 0,
          "single_valuation_excluded": 11098,
          "unbounded_family_controls": 40,
          "block_ceiling_first_descents": 142315,
          "block_equilibrium_checks": 3560,
          "GI_verified": 3,
          "GI_forgery_rejections": 3
        },
        "block_ceilings": {
          "1": "1",
          "2": "11/7",
          "3": "49/5",
          "4": "331/47",
          "5": "1121/13",
          "6": "1399/59",
          "7": "43289/1909",
          "8": "133963/1631",
          "9": "813601/13085",
          "10": "2473571/6487",
          "11": "14913449/84997",
          "12": "17965567/103427",
          "13": "270532081/502829",
          "14": "1625792467/3605639",
          "15": "4885766009/2428309",
          "16": "29333801579/24062143",
          "17": "88068513601/5077565",
          "18": "528550376899/149450423",
          "19": "3171988582729/985222181",
          "20": "146432511259/12433583",
          "21": "57113782541201/6719515981",
          "22": "171358527492787/2978678759",
          "23": "1028188503373849/43295774645",
          "24": "881330250710173/38189468201",
          "25": "18508485020727521/252223018333",
          "26": "22210452371802247/371236136555",
          "27": "333161183623544809/1170495537221",
          "28": "1998977068329828283/12307579633871"
        },
        "examples": [
          {
            "n": 9,
            "j": 2,
            "y": 11,
            "z": "-1/4"
          },
          {
            "n": 9,
            "j": 3,
            "y": 17,
            "z": "1/8"
          },
          {
            "n": 25,
            "j": 2,
            "y": 29,
            "z": "-1/4"
          },
          {
            "n": 27,
            "j": 3,
            "y": 47,
            "z": "-1/4"
          },
          {
            "n": 27,
            "j": 4,
            "y": 71,
            "z": "1/8"
          },
          {
            "n": 27,
            "j": 5,
            "y": 107,
            "z": "11/16"
          },
          {
            "n": 27,
            "j": 6,
            "y": 161,
            "z": "49/32"
          },
          {
            "n": 27,
            "j": 12,
            "y": 233,
            "z": "97385/16384"
          }
        ],
        "GI": {
          "factorization_step": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "algebra",
              "variables": [
                "D",
                "A",
                "L",
                "B",
                "e"
              ],
              "relation": "=",
              "expression": "(- (+ (* D (+ (* B L) e)) (* B A)) (+ (* B (+ (* D L) A)) (* D e)))"
            },
            "scope": "Specified polynomial identity or inequality over real assignments.",
            "verdict": "PROVED",
            "evidence": {
              "variables": [
                "D",
                "A",
                "L",
                "B",
                "e"
              ],
              "relation": "=",
              "expression": "(- (+ (* D (+ (* B L) e)) (* B A)) (+ (* B (+ (* D L) A)) (* D e)))",
              "mode": "identity"
            },
            "sha256": "455f5a8f90f7fbd7f4ccbb233eea8368482311fd2c3eae116c6a8e17eb193fa0"
          },
          "finite_height_does_not_prove_convergence": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(implies Diverges UnboundedShadowHeight)",
                "(implies NontrivialCycle (not ClusterExcluded))"
              ],
              "goal": "(not (or Diverges NontrivialCycle))"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "DISPROVED",
            "evidence": {
              "axioms": [
                "(implies Diverges UnboundedShadowHeight)",
                "(implies NontrivialCycle (not ClusterExcluded))"
              ],
              "goal": "(not (or Diverges NontrivialCycle))",
              "kind": "countermodel",
              "evidence": {
                "size": 1,
                "functions": {},
                "predicates": {
                  "ClusterExcluded": [
                    0
                  ],
                  "Diverges": [
                    0
                  ],
                  "NontrivialCycle": [
                    1
                  ],
                  "UnboundedShadowHeight": [
                    0
                  ]
                }
              }
            },
            "sha256": "a4dd5b594f52d6cd98b53577a37d752de47a5fccf378aa1349ce3ce0e28da31c"
          },
          "conditional_closure": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(implies BadOrbit (or Diverges NontrivialCycle))",
                "(implies Diverges UnboundedShadowHeight)",
                "(not UnboundedShadowHeight)",
                "(implies NontrivialCycle (not ClusterExcluded))",
                "ClusterExcluded"
              ],
              "goal": "(not BadOrbit)"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "PROVED",
            "evidence": {
              "axioms": [
                "(implies BadOrbit (or Diverges NontrivialCycle))",
                "(implies Diverges UnboundedShadowHeight)",
                "(not UnboundedShadowHeight)",
                "(implies NontrivialCycle (not ClusterExcluded))",
                "ClusterExcluded"
              ],
              "goal": "(not BadOrbit)",
              "kind": "tableau",
              "evidence": [
                {
                  "index": 0,
                  "term": null,
                  "children": [
                    1,
                    10
                  ]
                },
                {
                  "index": 1,
                  "term": null,
                  "children": [
                    2,
                    8
                  ]
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    3
                  ]
                },
                {
                  "index": 3,
                  "term": null,
                  "children": [
                    4,
                    6
                  ]
                },
                {
                  "index": 5,
                  "term": null,
                  "children": [
                    5
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 5,
                  "term": null,
                  "children": [
                    7
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    9
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 1,
                  "term": null,
                  "children": [
                    11,
                    22
                  ]
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    12
                  ]
                },
                {
                  "index": 3,
                  "term": null,
                  "children": [
                    13,
                    17
                  ]
                },
                {
                  "index": 5,
                  "term": null,
                  "children": [
                    14
                  ]
                },
                {
                  "index": 6,
                  "term": null,
                  "children": [
                    15,
                    16
                  ]
                },
                {
                  "close": true
                },
                {
                  "close": true
                },
                {
                  "index": 5,
                  "term": null,
                  "children": [
                    18
                  ]
                },
                {
                  "index": 6,
                  "term": null,
                  "children": [
                    19,
                    20
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 9,
                  "term": null,
                  "children": [
                    21
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    23
                  ]
                },
                {
                  "close": true
                }
              ]
            },
            "sha256": "ab88d2492519fb5258591aae644e03822292e0f50ea6ed6289c2b4078fa049d7"
          }
        },
        "source_sha256": {
          "CornfieldLabs_Collatz_Dual_Arithmetic_Closure.py": "eb3f59e03be7d48ef490a747b4ef175427f80f4464cb797fff9c1f875ed93cc6",
          "CornfieldLabs_Collatz_Arithmetic_Transport.py": "38f6dbc3e7cf36bc73451c1eb0e55130a6f7401cee20b045a0d776180ed8330e",
          "CornfieldLabs_Collatz_Singularity_Exclusion.py": "7ff560950dc8eff3692fd843bd0a1e02b2bf59c973de44b84efc1c51cc96e29b",
          "CornfieldLabs_Collatz_Spectral_Carry_Closure.py": "571d84fbea440bfc92ad2db942e7ab9d8d2a544d88a22c2151062188b5510029",
          "CornfieldLabs_Ramanujan_Protocol.py": "c7b4ab96aec44b17946a09d80f23a3cb2a4a85e7689daee8babdc1c901ee9629",
          "agent_gi_conjecture_generator.py": "d27a5eb1e6ce177bcdab1807fb70ca68a733eb82657d8137883db8e1187ac0ce"
        },
        "proof_status": "OPEN: bounded-height synchronized shadows and clustered defects excluded only within stated hypotheses"
      },
      "sha256": "9e17f01dc93651cd0005db99927c074719010b22167a984d6d844497e7c49c18"
    }
  ],
  "pin": "9e17f01dc93651cd0005db99927c074719010b22167a984d6d844497e7c49c18"
}
"""

# ========================================================================
# COLLATZ_DUAL_RESULTS.txt
FILES['COLLATZ_DUAL_RESULTS.txt'] = r"""Altered ledger rejected
{
  "seeds": 4480,
  "odd_steps": 286720,
  "strict_records": 11699,
  "canonical_shadow_checks": 11699,
  "joint_shadow_checks": 11699,
  "exact_even_denominator_checks": 7221,
  "cluster_words": 7695,
  "positive_cluster_candidates": 7283,
  "cluster_integral": 0,
  "cluster_divisibility_excluded": 7283,
  "cluster_height_excluded": 7269,
  "single_valuation_words": 11560,
  "positive_single_valuation_candidates": 11098,
  "single_valuation_integral": 0,
  "single_valuation_excluded": 11098,
  "unbounded_family_controls": 40,
  "block_ceiling_first_descents": 142315,
  "block_equilibrium_checks": 3560,
  "GI_verified": 3,
  "GI_forgery_rejections": 3
}
GI {'factorization_step': 'PROVED', 'finite_height_does_not_prove_convergence': 'DISPROVED', 'conditional_closure': 'PROVED'}
PIN 9e17f01dc93651cd0005db99927c074719010b22167a984d6d844497e7c49c18
elapsed_seconds 1.4934540500007643
PASS 9e17f01dc93651cd0005db99927c074719010b22167a984d6d844497e7c49c18
elapsed_seconds 1.398962644000676
"""

# ========================================================================
# COLLATZ_EXTINCTION_DELTA_EVIDENCE.json
FILES['COLLATZ_EXTINCTION_DELTA_EVIDENCE.json'] = r"""{
  "status": "OPEN",
  "counts": {
    "all_word_repetition_checks": 65280,
    "actual_prefix_repetition_checks": 131072,
    "periodic_rational_checks": 8190,
    "small_residue_checks": 8190,
    "nested_expanding_prefix_checks": 6
  },
  "sieve": {
    "depth": 28,
    "total_classes": 268435456,
    "coefficient_survivors": 3524586,
    "coefficient_covered_classes": 264910870,
    "first_crossings": [
      0,
      1,
      1,
      0,
      1,
      2,
      0,
      3,
      7,
      0,
      12,
      0,
      30,
      85,
      0,
      173,
      476,
      0,
      961,
      0,
      2652,
      8045,
      0,
      17637,
      51033,
      0,
      108950,
      312455,
      0
    ],
    "finite_exception_checks": 0,
    "finite_exceptions": {},
    "unresolved_finite_exceptions": [],
    "survivor_fraction": 0.013130106031894684
  },
  "long_runs": [
    {
      "index": 0,
      "block": "110",
      "repeats": 1,
      "prior_steps": 0,
      "prefix_length": 3,
      "minimum_seed_lower_bound_bits": 0,
      "least_residue_bits": 2,
      "exact_prefix_lower_bound_bits": 2,
      "coarse_exclusion_margin": -3
    },
    {
      "index": 1,
      "block": "111",
      "repeats": 4,
      "prior_steps": 3,
      "prefix_length": 15,
      "minimum_seed_lower_bound_bits": 6,
      "least_residue_bits": 15,
      "exact_prefix_lower_bound_bits": 8,
      "coarse_exclusion_margin": 3
    },
    {
      "index": 2,
      "block": "110",
      "repeats": 16,
      "prior_steps": 15,
      "prefix_length": 63,
      "minimum_seed_lower_bound_bits": 35,
      "least_residue_bits": 62,
      "exact_prefix_lower_bound_bits": 41,
      "coarse_exclusion_margin": 27
    },
    {
      "index": 3,
      "block": "111",
      "repeats": 64,
      "prior_steps": 63,
      "prefix_length": 255,
      "minimum_seed_lower_bound_bits": 151,
      "least_residue_bits": 254,
      "exact_prefix_lower_bound_bits": 178,
      "coarse_exclusion_margin": 123
    },
    {
      "index": 4,
      "block": "110",
      "repeats": 256,
      "prior_steps": 255,
      "prefix_length": 1023,
      "minimum_seed_lower_bound_bits": 615,
      "least_residue_bits": 1023,
      "exact_prefix_lower_bound_bits": 646,
      "coarse_exclusion_margin": 507
    },
    {
      "index": 5,
      "block": "111",
      "repeats": 1024,
      "prior_steps": 1023,
      "prefix_length": 4095,
      "minimum_seed_lower_bound_bits": 2470,
      "least_residue_bits": 4095,
      "exact_prefix_lower_bound_bits": 2903,
      "coarse_exclusion_margin": 2043
    }
  ],
  "ledger": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "kind": "audits",
        "counts": {
          "all_word_repetition_checks": 65280,
          "actual_prefix_repetition_checks": 131072,
          "periodic_rational_checks": 8190,
          "small_residue_checks": 8190,
          "nested_expanding_prefix_checks": 6
        }
      },
      "sha256": "d99889aca441113fccb81335f1f44b24e8453eb6cb2edc6b8b5c1dc98a23133d"
    },
    {
      "index": 1,
      "previous": "d99889aca441113fccb81335f1f44b24e8453eb6cb2edc6b8b5c1dc98a23133d",
      "payload": {
        "kind": "sieve",
        "depth": 28,
        "total_classes": 268435456,
        "coefficient_survivors": 3524586,
        "coefficient_covered_classes": 264910870,
        "first_crossings": [
          0,
          1,
          1,
          0,
          1,
          2,
          0,
          3,
          7,
          0,
          12,
          0,
          30,
          85,
          0,
          173,
          476,
          0,
          961,
          0,
          2652,
          8045,
          0,
          17637,
          51033,
          0,
          108950,
          312455,
          0
        ],
        "finite_exception_checks": 0,
        "finite_exceptions": {},
        "unresolved_finite_exceptions": [],
        "survivor_fraction": 0.013130106031894684
      },
      "sha256": "04072a6216e0635dcd056e62b9322e2540057f6c3485bd7c7e760b62e19e7d14"
    },
    {
      "index": 2,
      "previous": "04072a6216e0635dcd056e62b9322e2540057f6c3485bd7c7e760b62e19e7d14",
      "payload": {
        "kind": "long_runs",
        "rows": [
          {
            "index": 0,
            "block": "110",
            "repeats": 1,
            "prior_steps": 0,
            "prefix_length": 3,
            "minimum_seed_lower_bound_bits": 0,
            "least_residue_bits": 2,
            "exact_prefix_lower_bound_bits": 2,
            "coarse_exclusion_margin": -3
          },
          {
            "index": 1,
            "block": "111",
            "repeats": 4,
            "prior_steps": 3,
            "prefix_length": 15,
            "minimum_seed_lower_bound_bits": 6,
            "least_residue_bits": 15,
            "exact_prefix_lower_bound_bits": 8,
            "coarse_exclusion_margin": 3
          },
          {
            "index": 2,
            "block": "110",
            "repeats": 16,
            "prior_steps": 15,
            "prefix_length": 63,
            "minimum_seed_lower_bound_bits": 35,
            "least_residue_bits": 62,
            "exact_prefix_lower_bound_bits": 41,
            "coarse_exclusion_margin": 27
          },
          {
            "index": 3,
            "block": "111",
            "repeats": 64,
            "prior_steps": 63,
            "prefix_length": 255,
            "minimum_seed_lower_bound_bits": 151,
            "least_residue_bits": 254,
            "exact_prefix_lower_bound_bits": 178,
            "coarse_exclusion_margin": 123
          },
          {
            "index": 4,
            "block": "110",
            "repeats": 256,
            "prior_steps": 255,
            "prefix_length": 1023,
            "minimum_seed_lower_bound_bits": 615,
            "least_residue_bits": 1023,
            "exact_prefix_lower_bound_bits": 646,
            "coarse_exclusion_margin": 507
          },
          {
            "index": 5,
            "block": "111",
            "repeats": 1024,
            "prior_steps": 1023,
            "prefix_length": 4095,
            "minimum_seed_lower_bound_bits": 2470,
            "least_residue_bits": 4095,
            "exact_prefix_lower_bound_bits": 2903,
            "coarse_exclusion_margin": 2043
          }
        ]
      },
      "sha256": "0a5c960709af30076a870cf98f974a097d6e3da85386a794f123c02e4d8cef42"
    }
  ],
  "ledger_tip": "0a5c960709af30076a870cf98f974a097d6e3da85386a794f123c02e4d8cef42",
  "source_sha256": "26e420ef0f86447a4541f517a94a018819b95b53ae3b32bc008717b1f56dbcf9",
  "seconds": 3.325
}
"""

# ========================================================================
# COLLATZ_FINAL_HARVEST_EVIDENCE.json
FILES['COLLATZ_FINAL_HARVEST_EVIDENCE.json'] = r"""{
  "GI": {
    "counterexample_population_conditional": {
      "claim": {
        "axioms": [
          "(implies Counterexample InfiniteCriticalMass)",
          "(implies SummableShellCover (not InfiniteCriticalMass))",
          "SummableShellCover"
        ],
        "goal": "(not Counterexample)",
        "kind": "logic"
      },
      "evidence": {
        "axioms": [
          "(implies Counterexample InfiniteCriticalMass)",
          "(implies SummableShellCover (not InfiniteCriticalMass))",
          "SummableShellCover"
        ],
        "evidence": [
          {
            "children": [
              1,
              5
            ],
            "index": 0,
            "term": null
          },
          {
            "children": [
              2,
              3
            ],
            "index": 1,
            "term": null
          },
          {
            "close": true
          },
          {
            "children": [
              4
            ],
            "index": 3,
            "term": null
          },
          {
            "close": true
          },
          {
            "children": [
              6,
              7
            ],
            "index": 1,
            "term": null
          },
          {
            "close": true
          },
          {
            "children": [
              8
            ],
            "index": 3,
            "term": null
          },
          {
            "children": [
              9
            ],
            "index": 5,
            "term": null
          },
          {
            "close": true
          }
        ],
        "goal": "(not Counterexample)",
        "kind": "tableau"
      },
      "schema": "agent-gi11-v1",
      "scope": "Classical first-order consequence of exactly the supplied axioms.",
      "sha256": "82d86944ac3480af79e079d786328be5fb5ad6140c7577598f9744fc8adb2f58",
      "verdict": "PROVED"
    },
    "critical_mass_closure": {
      "claim": {
        "axioms": [
          "(implies Counterexample InfiniteCriticalMass)",
          "(not InfiniteCriticalMass)"
        ],
        "goal": "(not Counterexample)",
        "kind": "logic"
      },
      "evidence": {
        "axioms": [
          "(implies Counterexample InfiniteCriticalMass)",
          "(not InfiniteCriticalMass)"
        ],
        "evidence": [
          {
            "children": [
              1,
              4
            ],
            "index": 0,
            "term": null
          },
          {
            "children": [
              2
            ],
            "index": 1,
            "term": null
          },
          {
            "children": [
              3
            ],
            "index": 2,
            "term": null
          },
          {
            "close": true
          },
          {
            "children": [
              5
            ],
            "index": 1,
            "term": null
          },
          {
            "close": true
          }
        ],
        "goal": "(not Counterexample)",
        "kind": "tableau"
      },
      "schema": "agent-gi11-v1",
      "scope": "Classical first-order consequence of exactly the supplied axioms.",
      "sha256": "2838aa2336b520c9762d736eb1448a6cb077b6e6c5cd35954f081f3e7610bfac",
      "verdict": "PROVED"
    },
    "finite_shells_do_not_certify_tail": {
      "claim": {
        "axioms": [
          "FiniteShellsCertified"
        ],
        "goal": "InfiniteTailSummable",
        "kind": "logic"
      },
      "evidence": {
        "axioms": [
          "FiniteShellsCertified"
        ],
        "evidence": {
          "functions": {},
          "predicates": {
            "FiniteShellsCertified": [
              1
            ],
            "InfiniteTailSummable": [
              0
            ]
          },
          "size": 1
        },
        "goal": "InfiniteTailSummable",
        "kind": "countermodel"
      },
      "schema": "agent-gi11-v1",
      "scope": "Classical first-order consequence of exactly the supplied axioms.",
      "sha256": "36d98ff7b9dee449c3c3b2f5acf96879c60337a4902b962f9e182d69599cb24d",
      "verdict": "DISPROVED"
    },
    "local_inverse_contraction_obstruction": {
      "claim": {
        "axioms": [
          "(implies LocalContraction FiniteAncestorMass)",
          "(not FiniteAncestorMass)"
        ],
        "goal": "(not LocalContraction)",
        "kind": "logic"
      },
      "evidence": {
        "axioms": [
          "(implies LocalContraction FiniteAncestorMass)",
          "(not FiniteAncestorMass)"
        ],
        "evidence": [
          {
            "children": [
              1,
              4
            ],
            "index": 0,
            "term": null
          },
          {
            "children": [
              2
            ],
            "index": 1,
            "term": null
          },
          {
            "children": [
              3
            ],
            "index": 2,
            "term": null
          },
          {
            "close": true
          },
          {
            "children": [
              5
            ],
            "index": 1,
            "term": null
          },
          {
            "close": true
          }
        ],
        "goal": "(not LocalContraction)",
        "kind": "tableau"
      },
      "schema": "agent-gi11-v1",
      "scope": "Classical first-order consequence of exactly the supplied axioms.",
      "sha256": "a3e758080494bb127ea4572e0ee63a234e14cdd24e6095d3fa54464b2a1f656a",
      "verdict": "PROVED"
    }
  },
  "agent_gi_sha256": "d27a5eb1e6ce177bcdab1807fb70ca68a733eb82657d8137883db8e1187ac0ce",
  "counts": {
    "distinct_reverse_states_of_5": 15745,
    "independent_parity_words": 32766,
    "independent_stopping_time_replays": 32766,
    "memoized_shortcut_operations": 14150402,
    "native_GI_reports": 4,
    "starting_integers": 8388607
  },
  "finite_partial_mass_upper_dyadic": {
    "16": "65739/262144",
    "17/8": "35949711/262144",
    "3": "7425909/65536",
    "32": "0",
    "4": "688195/8192",
    "8": "214037/16384"
  },
  "inverse_target_5_layers": [
    {
      "count": 1,
      "cumulative_count": 1,
      "depth": 0,
      "weight_lower_dyadic": "1/8"
    },
    {
      "count": 2,
      "cumulative_count": 3,
      "depth": 1,
      "weight_lower_dyadic": "5/16"
    },
    {
      "count": 2,
      "cumulative_count": 5,
      "depth": 2,
      "weight_lower_dyadic": "5/32"
    },
    {
      "count": 3,
      "cumulative_count": 8,
      "depth": 3,
      "weight_lower_dyadic": "9/64"
    },
    {
      "count": 3,
      "cumulative_count": 11,
      "depth": 4,
      "weight_lower_dyadic": "5/64"
    },
    {
      "count": 5,
      "cumulative_count": 16,
      "depth": 5,
      "weight_lower_dyadic": "11/128"
    },
    {
      "count": 7,
      "cumulative_count": 23,
      "depth": 6,
      "weight_lower_dyadic": "37/256"
    },
    {
      "count": 11,
      "cumulative_count": 34,
      "depth": 7,
      "weight_lower_dyadic": "137/512"
    },
    {
      "count": 14,
      "cumulative_count": 48,
      "depth": 8,
      "weight_lower_dyadic": "225/1024"
    },
    {
      "count": 19,
      "cumulative_count": 67,
      "depth": 9,
      "weight_lower_dyadic": "509/2048"
    },
    {
      "count": 23,
      "cumulative_count": 90,
      "depth": 10,
      "weight_lower_dyadic": "371/2048"
    },
    {
      "count": 30,
      "cumulative_count": 120,
      "depth": 11,
      "weight_lower_dyadic": "669/4096"
    },
    {
      "count": 40,
      "cumulative_count": 160,
      "depth": 12,
      "weight_lower_dyadic": "1569/8192"
    },
    {
      "count": 53,
      "cumulative_count": 213,
      "depth": 13,
      "weight_lower_dyadic": "2637/16384"
    },
    {
      "count": 70,
      "cumulative_count": 283,
      "depth": 14,
      "weight_lower_dyadic": "5789/32768"
    },
    {
      "count": 94,
      "cumulative_count": 377,
      "depth": 15,
      "weight_lower_dyadic": "11361/65536"
    },
    {
      "count": 124,
      "cumulative_count": 501,
      "depth": 16,
      "weight_lower_dyadic": "9801/65536"
    },
    {
      "count": 167,
      "cumulative_count": 668,
      "depth": 17,
      "weight_lower_dyadic": "21239/131072"
    },
    {
      "count": 224,
      "cumulative_count": 892,
      "depth": 18,
      "weight_lower_dyadic": "47365/262144"
    },
    {
      "count": 297,
      "cumulative_count": 1189,
      "depth": 19,
      "weight_lower_dyadic": "100673/524288"
    },
    {
      "count": 392,
      "cumulative_count": 1581,
      "depth": 20,
      "weight_lower_dyadic": "193193/1048576"
    },
    {
      "count": 524,
      "cumulative_count": 2105,
      "depth": 21,
      "weight_lower_dyadic": "369813/2097152"
    },
    {
      "count": 700,
      "cumulative_count": 2805,
      "depth": 22,
      "weight_lower_dyadic": "345063/2097152"
    },
    {
      "count": 936,
      "cumulative_count": 3741,
      "depth": 23,
      "weight_lower_dyadic": "745881/4194304"
    },
    {
      "count": 1246,
      "cumulative_count": 4987,
      "depth": 24,
      "weight_lower_dyadic": "1486369/8388608"
    },
    {
      "count": 1660,
      "cumulative_count": 6647,
      "depth": 25,
      "weight_lower_dyadic": "3044197/16777216"
    },
    {
      "count": 2215,
      "cumulative_count": 8862,
      "depth": 26,
      "weight_lower_dyadic": "6784773/33554432"
    },
    {
      "count": 2953,
      "cumulative_count": 11815,
      "depth": 27,
      "weight_lower_dyadic": "14363641/67108864"
    },
    {
      "count": 3930,
      "cumulative_count": 15745,
      "depth": 28,
      "weight_lower_dyadic": "29465561/134217728"
    }
  ],
  "necessary_time_budget_asymptotic": {
    "linear_coefficient": 2.158636199249026,
    "log2_correction_coefficient": 0.5494193889181562,
    "p": 0.7310180516711582
  },
  "proof_obligation": "independent summable infinite shell upper bound",
  "shells": [
    {
      "j": 1,
      "maximum_shortcut_stopping_time": 5,
      "starts": 2,
      "survivors": {
        "16": 0,
        "17/8": 1,
        "3": 1,
        "32": 0,
        "4": 1,
        "8": 0
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 1,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 2,
      "maximum_shortcut_stopping_time": 11,
      "starts": 4,
      "survivors": {
        "16": 0,
        "17/8": 2,
        "3": 1,
        "32": 0,
        "4": 1,
        "8": 0
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 1,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 3,
      "maximum_shortcut_stopping_time": 13,
      "starts": 8,
      "survivors": {
        "16": 0,
        "17/8": 6,
        "3": 4,
        "32": 0,
        "4": 1,
        "8": 0
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 4,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 4,
      "maximum_shortcut_stopping_time": 70,
      "starts": 16,
      "survivors": {
        "16": 2,
        "17/8": 11,
        "3": 8,
        "32": 0,
        "4": 2,
        "8": 2
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 5,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 5,
      "maximum_shortcut_stopping_time": 71,
      "starts": 32,
      "survivors": {
        "16": 0,
        "17/8": 24,
        "3": 14,
        "32": 0,
        "4": 9,
        "8": 6
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 6,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 6,
      "maximum_shortcut_stopping_time": 75,
      "starts": 64,
      "survivors": {
        "16": 0,
        "17/8": 52,
        "3": 33,
        "32": 0,
        "4": 21,
        "8": 17
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 22,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 7,
      "maximum_shortcut_stopping_time": 81,
      "starts": 128,
      "survivors": {
        "16": 0,
        "17/8": 106,
        "3": 79,
        "32": 0,
        "4": 57,
        "8": 37
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 29,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 8,
      "maximum_shortcut_stopping_time": 91,
      "starts": 256,
      "survivors": {
        "16": 0,
        "17/8": 215,
        "3": 170,
        "32": 0,
        "4": 125,
        "8": 62
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 37,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 9,
      "maximum_shortcut_stopping_time": 113,
      "starts": 512,
      "survivors": {
        "16": 0,
        "17/8": 438,
        "3": 336,
        "32": 0,
        "4": 252,
        "8": 118
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 46,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 10,
      "maximum_shortcut_stopping_time": 115,
      "starts": 1024,
      "survivors": {
        "16": 0,
        "17/8": 919,
        "3": 697,
        "32": 0,
        "4": 527,
        "8": 194
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 176,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 11,
      "maximum_shortcut_stopping_time": 150,
      "starts": 2048,
      "survivors": {
        "16": 0,
        "17/8": 1846,
        "3": 1479,
        "32": 0,
        "4": 1104,
        "8": 309
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 232,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 12,
      "maximum_shortcut_stopping_time": 165,
      "starts": 4096,
      "survivors": {
        "16": 0,
        "17/8": 3739,
        "3": 3052,
        "32": 0,
        "4": 2257,
        "8": 540
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 299,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 13,
      "maximum_shortcut_stopping_time": 174,
      "starts": 8192,
      "survivors": {
        "16": 0,
        "17/8": 7696,
        "3": 6095,
        "32": 0,
        "4": 4595,
        "8": 844
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 1093,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 14,
      "maximum_shortcut_stopping_time": 194,
      "starts": 16384,
      "survivors": {
        "16": 0,
        "17/8": 15426,
        "3": 12467,
        "32": 0,
        "4": 9366,
        "8": 1509
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 1471,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 15,
      "maximum_shortcut_stopping_time": 214,
      "starts": 32768,
      "survivors": {
        "16": 0,
        "17/8": 31229,
        "3": 25742,
        "32": 0,
        "4": 18910,
        "8": 2517
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 1941,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 16,
      "maximum_shortcut_stopping_time": 223,
      "starts": 65536,
      "survivors": {
        "16": 0,
        "17/8": 62254,
        "3": 51736,
        "32": 0,
        "4": 38421,
        "8": 4481
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 2517,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 17,
      "maximum_shortcut_stopping_time": 278,
      "starts": 131072,
      "survivors": {
        "16": 1,
        "17/8": 126392,
        "3": 105416,
        "32": 0,
        "4": 78975,
        "8": 8743
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 9402,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 18,
      "maximum_shortcut_stopping_time": 295,
      "starts": 262144,
      "survivors": {
        "16": 1,
        "17/8": 253024,
        "3": 214548,
        "32": 0,
        "4": 162477,
        "8": 15411
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 12616,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 19,
      "maximum_shortcut_stopping_time": 329,
      "starts": 524288,
      "survivors": {
        "16": 5,
        "17/8": 507740,
        "3": 437969,
        "32": 0,
        "4": 327795,
        "8": 29354
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 16664,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 20,
      "maximum_shortcut_stopping_time": 349,
      "starts": 1048576,
      "survivors": {
        "16": 16,
        "17/8": 1024749,
        "3": 873501,
        "32": 0,
        "4": 663054,
        "8": 53733
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 60460,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 21,
      "maximum_shortcut_stopping_time": 374,
      "starts": 2097152,
      "survivors": {
        "16": 17,
        "17/8": 2051561,
        "3": 1773587,
        "32": 0,
        "4": 1332807,
        "8": 103160
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 82160,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    },
    {
      "j": 22,
      "maximum_shortcut_stopping_time": 416,
      "starts": 4194304,
      "survivors": {
        "16": 41,
        "17/8": 4117161,
        "3": 3595410,
        "32": 0,
        "4": 2682250,
        "8": 194708
      },
      "unconditional_survivor_lower": {
        "16": 0,
        "17/8": 110056,
        "3": 0,
        "32": 0,
        "4": 0,
        "8": 0
      }
    }
  ],
  "source_manifest": {
    "CornfieldLabs_Collatz_Adaptive_Equilibrium.py": "43548aeb8e79850c5edab7458a37812d25e2a02ee02df077424798f5bb9f888b",
    "CornfieldLabs_Collatz_Arithmetic_Burst_Extinction.py": "14b1d1db4df9b2db980ab38be3982079d6fb0c4df7edf5c183719dc31fc7cd24",
    "CornfieldLabs_Collatz_Arithmetic_Extinction.py": "26e420ef0f86447a4541f517a94a018819b95b53ae3b32bc008717b1f56dbcf9",
    "CornfieldLabs_Collatz_Arithmetic_Rigidity.py": "ef26abeb9a9985ecd2b10edf58c604554ececdbe2add7dac5d717a627f33e854",
    "CornfieldLabs_Collatz_Arithmetic_Transport.py": "38f6dbc3e7cf36bc73451c1eb0e55130a6f7401cee20b045a0d776180ed8330e",
    "CornfieldLabs_Collatz_Binary_Extinction.py": "b28c490e554262c4bd68e2aa0f5cc92e62d0da99e47cd1ebf15497ed0a39c47b",
    "CornfieldLabs_Collatz_Collective_Convergence.py": "1e0f2535f108c8e3a10545aa02e251656127d6290e6b83d26358703c92f6f329",
    "CornfieldLabs_Collatz_Complexity_Contraction.py": "833fdd41db0dad3c61e1fc0aceade22d9c6bb2d9113a8ac9d8b2739851ea5380",
    "CornfieldLabs_Collatz_Dual_Arithmetic_Closure.py": "eb3f59e03be7d48ef490a747b4ef175427f80f4464cb797fff9c1f875ed93cc6",
    "CornfieldLabs_Collatz_Final_Harvest.py": "592d33828f82bbde373b10dc9f420e7cdf6166284c76187be252fcb963590850",
    "CornfieldLabs_Collatz_Inverse_Basin_Completion.py": "c9085a17ea9286d35198696afb267c2563f297236d64ee280eaad12606bcd8eb",
    "CornfieldLabs_Collatz_Omega.py": "7b6e582d503c4763bffdecf056bd33b892f8a41f233ae86273115a43d0754ebe",
    "CornfieldLabs_Collatz_Persistent_Descent.py": "929394d79caf76652a9c2f5898ba88416ce021d0a37f3ec9064fe217276ebdcc",
    "CornfieldLabs_Collatz_Population_Collapse.py": "3f925beb5b6cc0c7c5197066d9e65b9443fe542ef047d5cca8875bc8024c5232",
    "CornfieldLabs_Collatz_Recursive_Closure.py": "f26d3b8b37a9e75285a1e152d6a669f900f52b1e0233d13a905fb20581725899",
    "CornfieldLabs_Collatz_Singularity_Exclusion.py": "7ff560950dc8eff3692fd843bd0a1e02b2bf59c973de44b84efc1c51cc96e29b",
    "CornfieldLabs_Collatz_Spectral_Carry_Closure.py": "571d84fbea440bfc92ad2db942e7ab9d8d2a544d88a22c2151062188b5510029",
    "CornfieldLabs_Collatz_Spectral_Discrepancy.py": "7c5bc9f0f536efbc132662bf1efd6f419a41cc3acbfbef027175ca9c5e902d71",
    "CornfieldLabs_Collatz_Spectral_Equilibrium.py": "68d0590146c017f141b42d6ecd6fef222c24f7f7682e65e5cdcd68ea7ff13535",
    "CornfieldLabs_Collatz_Spectral_Memory_Collapse.py": "9ff1d47ef2b8a637e7e08e48863ec190d54c6ec2590f44eeb6cfb0dd57fe311d"
  },
  "status": "OPEN",
  "verified_starting_range": [
    1,
    8388607
  ]
}
"""

# ========================================================================
# COLLATZ_FINAL_HARVEST_RESULTS.txt
FILES['COLLATZ_FINAL_HARVEST_RESULTS.txt'] = r"""{
  "status": "OPEN",
  "verified_starting_range": [
    1,
    8388607
  ],
  "counts": {
    "starting_integers": 8388607,
    "memoized_shortcut_operations": 14150402,
    "independent_stopping_time_replays": 32766,
    "independent_parity_words": 32766,
    "distinct_reverse_states_of_5": 15745,
    "native_GI_reports": 4
  },
  "necessary_time_budget_asymptotic": {
    "p": 0.7310180516711582,
    "linear_coefficient": 2.158636199249026,
    "log2_correction_coefficient": 0.5494193889181562
  },
  "finite_partial_mass_upper_dyadic": {
    "17/8": "35949711/262144",
    "3": "7425909/65536",
    "4": "688195/8192",
    "8": "214037/16384",
    "16": "65739/262144",
    "32": "0"
  }
}
j, starts, max_time, survivors at 17j/8, 4j, 8j, 16j, 32j
1 2 5 1 1 0 0 0
2 4 11 2 1 0 0 0
3 8 13 6 1 0 0 0
4 16 70 11 2 2 2 0
5 32 71 24 9 6 0 0
6 64 75 52 21 17 0 0
7 128 81 106 57 37 0 0
8 256 91 215 125 62 0 0
9 512 113 438 252 118 0 0
10 1024 115 919 527 194 0 0
11 2048 150 1846 1104 309 0 0
12 4096 165 3739 2257 540 0 0
13 8192 174 7696 4595 844 0 0
14 16384 194 15426 9366 1509 0 0
15 32768 214 31229 18910 2517 0 0
16 65536 223 62254 38421 4481 0 0
17 131072 278 126392 78975 8743 1 0
18 262144 295 253024 162477 15411 1 0
19 524288 329 507740 327795 29354 5 0
20 1048576 349 1024749 663054 53733 16 0
21 2097152 374 2051561 1332807 103160 17 0
22 4194304 416 4117161 2682250 194708 41 0
GI {'critical_mass_closure': 'PROVED', 'finite_shells_do_not_certify_tail': 'DISPROVED', 'local_inverse_contraction_obstruction': 'PROVED', 'counterexample_population_conditional': 'PROVED'}
archived architectures 20
seconds 5.426781828999992
"""

# ========================================================================
# COLLATZ_INFINITY_EVIDENCE.json
FILES['COLLATZ_INFINITY_EVIDENCE.json'] = r"""{
  "rows": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "version": "collatz-infinity-1",
        "seed": 20261203,
        "counts": {
          "critical_word_checks": 81117,
          "cantor_prefix_checks": 2046,
          "dense_rational_witnesses": 728,
          "large_density_witnesses": 256,
          "record_seeds": 16384,
          "record_checks": 41622,
          "excluded_neighborhood_checks": 66365,
          "large_record_seeds": 256,
          "lift_steps": 5456,
          "cycle_words": 9840,
          "positive_rational_cycles": 9021,
          "integral_cycle_words": 8,
          "cycle_phase_checks": 67858,
          "GI_verified": 4,
          "GI_forgery_rejections": 4
        },
        "levels": [
          {
            "R": 1,
            "words": 1,
            "residues": 1,
            "modulus": 3,
            "min_positive_residue": 2,
            "density": "1/3"
          },
          {
            "R": 2,
            "words": 2,
            "residues": 2,
            "modulus": 9,
            "min_positive_residue": 2,
            "density": "2/9"
          },
          {
            "R": 3,
            "words": 3,
            "residues": 3,
            "modulus": 27,
            "min_positive_residue": 17,
            "density": "1/9"
          },
          {
            "R": 4,
            "words": 7,
            "residues": 6,
            "modulus": 81,
            "min_positive_residue": 20,
            "density": "2/27"
          },
          {
            "R": 5,
            "words": 12,
            "residues": 10,
            "modulus": 243,
            "min_positive_residue": 20,
            "density": "10/243"
          },
          {
            "R": 6,
            "words": 30,
            "residues": 22,
            "modulus": 729,
            "min_positive_residue": 161,
            "density": "22/729"
          },
          {
            "R": 7,
            "words": 85,
            "residues": 50,
            "modulus": 2187,
            "min_positive_residue": 161,
            "density": "50/2187"
          },
          {
            "R": 8,
            "words": 173,
            "residues": 104,
            "modulus": 6561,
            "min_positive_residue": 161,
            "density": "104/6561"
          },
          {
            "R": 9,
            "words": 476,
            "residues": 254,
            "modulus": 19683,
            "min_positive_residue": 161,
            "density": "254/19683"
          },
          {
            "R": 10,
            "words": 961,
            "residues": 538,
            "modulus": 59049,
            "min_positive_residue": 182,
            "density": "538/59049"
          },
          {
            "R": 11,
            "words": 2652,
            "residues": 1302,
            "modulus": 177147,
            "min_positive_residue": 182,
            "density": "434/59049"
          },
          {
            "R": 12,
            "words": 8045,
            "residues": 3202,
            "modulus": 531441,
            "min_positive_residue": 206,
            "density": "3202/531441"
          },
          {
            "R": 13,
            "words": 17637,
            "residues": 7553,
            "modulus": 1594323,
            "min_positive_residue": 206,
            "density": "7553/1594323"
          },
          {
            "R": 14,
            "words": 51033,
            "residues": 19206,
            "modulus": 4782969,
            "min_positive_residue": 233,
            "density": "2134/531441"
          }
        ],
        "dense_examples": [
          {
            "unit": 1,
            "depth": 1,
            "rational": "47/128",
            "prefix": [
              2,
              2,
              2,
              2
            ],
            "first_critical_ones": 3
          },
          {
            "unit": 2,
            "depth": 1,
            "rational": "47/64",
            "prefix": [
              2,
              2,
              2,
              1
            ],
            "first_critical_ones": 2
          },
          {
            "unit": 1,
            "depth": 2,
            "rational": "269/512",
            "prefix": [
              2,
              2,
              2,
              2,
              2
            ],
            "first_critical_ones": 4
          },
          {
            "unit": 2,
            "depth": 2,
            "rational": "269/256",
            "prefix": [
              2,
              2,
              2,
              2,
              1
            ],
            "first_critical_ones": 2
          },
          {
            "unit": 4,
            "depth": 2,
            "rational": "2189/131072",
            "prefix": [
              2,
              2,
              2,
              6,
              6
            ],
            "first_critical_ones": 18
          },
          {
            "unit": 5,
            "depth": 2,
            "rational": "2189/16384",
            "prefix": [
              2,
              2,
              2,
              6,
              3
            ],
            "first_critical_ones": 13
          },
          {
            "unit": 7,
            "depth": 2,
            "rational": "269/2048",
            "prefix": [
              2,
              2,
              2,
              2,
              4
            ],
            "first_critical_ones": 7
          },
          {
            "unit": 8,
            "depth": 2,
            "rational": "2189/65536",
            "prefix": [
              2,
              2,
              2,
              6,
              5
            ],
            "first_critical_ones": 16
          }
        ],
        "lifts": [
          {
            "N": 16,
            "seed_bits": 17,
            "modulus_exponent": 8,
            "tail_fraction": "9/16"
          },
          {
            "N": 64,
            "seed_bits": 65,
            "modulus_exponent": 32,
            "tail_fraction": "33/64"
          },
          {
            "N": 256,
            "seed_bits": 257,
            "modulus_exponent": 128,
            "tail_fraction": "129/256"
          },
          {
            "N": 1024,
            "seed_bits": 1025,
            "modulus_exponent": 512,
            "tail_fraction": "513/1024"
          },
          {
            "N": 4096,
            "seed_bits": 4097,
            "modulus_exponent": 2048,
            "tail_fraction": "2049/4096"
          }
        ],
        "gi_reports": {
          "reserve_affine_step": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "algebra",
              "variables": [
                "p",
                "x",
                "b",
                "q"
              ],
              "relation": "=",
              "expression": "(- (+ (* p (+ (* q x) 1)) b) (+ (* p q x) p b))"
            },
            "scope": "Specified polynomial identity or inequality over real assignments.",
            "verdict": "PROVED",
            "evidence": {
              "variables": [
                "p",
                "x",
                "b",
                "q"
              ],
              "relation": "=",
              "expression": "(- (+ (* p (+ (* q x) 1)) b) (+ (* p q x) p b))",
              "mode": "identity"
            },
            "sha256": "83185b73d85c9f402a2191edbac45e26b0acaeacf832cd390d84ed00194e0988"
          },
          "null_set_does_not_exclude_limit": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(implies Diverges CriticalLimit)",
                "(not PositivePointInCriticalSet)"
              ],
              "goal": "(not Diverges)"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "DISPROVED",
            "evidence": {
              "axioms": [
                "(implies Diverges CriticalLimit)",
                "(not PositivePointInCriticalSet)"
              ],
              "goal": "(not Diverges)",
              "kind": "countermodel",
              "evidence": {
                "size": 1,
                "functions": {},
                "predicates": {
                  "CriticalLimit": [
                    1
                  ],
                  "Diverges": [
                    1
                  ],
                  "PositivePointInCriticalSet": [
                    0
                  ]
                }
              }
            },
            "sha256": "918b8fc62eada90363a831149a06fc22d8e1372236f1a0cddb7a0375fa71b563"
          },
          "cycle_separate_obligation": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(implies Diverges CriticalLimit)",
                "(not CriticalLimit)"
              ],
              "goal": "(not NontrivialCycle)"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "DISPROVED",
            "evidence": {
              "axioms": [
                "(implies Diverges CriticalLimit)",
                "(not CriticalLimit)"
              ],
              "goal": "(not NontrivialCycle)",
              "kind": "countermodel",
              "evidence": {
                "size": 1,
                "functions": {},
                "predicates": {
                  "CriticalLimit": [
                    0
                  ],
                  "Diverges": [
                    0
                  ],
                  "NontrivialCycle": [
                    1
                  ]
                }
              }
            },
            "sha256": "8610b2e47627f8279e32e5789f15610bf03251f8ce999c3f011349ed000ed2ba"
          },
          "conditional_both_cases": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(implies BadOrbit (or Diverges NontrivialCycle))",
                "(implies Diverges CriticalLimit)",
                "(not CriticalLimit)",
                "(not NontrivialCycle)"
              ],
              "goal": "(not BadOrbit)"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "PROVED",
            "evidence": {
              "axioms": [
                "(implies BadOrbit (or Diverges NontrivialCycle))",
                "(implies Diverges CriticalLimit)",
                "(not CriticalLimit)",
                "(not NontrivialCycle)"
              ],
              "goal": "(not BadOrbit)",
              "kind": "tableau",
              "evidence": [
                {
                  "index": 0,
                  "term": null,
                  "children": [
                    1,
                    8
                  ]
                },
                {
                  "index": 1,
                  "term": null,
                  "children": [
                    2,
                    6
                  ]
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    3
                  ]
                },
                {
                  "index": 3,
                  "term": null,
                  "children": [
                    4
                  ]
                },
                {
                  "index": 4,
                  "term": null,
                  "children": [
                    5
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    7
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 1,
                  "term": null,
                  "children": [
                    9,
                    15
                  ]
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    10
                  ]
                },
                {
                  "index": 3,
                  "term": null,
                  "children": [
                    11
                  ]
                },
                {
                  "index": 4,
                  "term": null,
                  "children": [
                    12
                  ]
                },
                {
                  "index": 5,
                  "term": null,
                  "children": [
                    13,
                    14
                  ]
                },
                {
                  "close": true
                },
                {
                  "close": true
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    16
                  ]
                },
                {
                  "close": true
                }
              ]
            },
            "sha256": "ae7f11bc20c4a1a85768a8687621532d371473e6623f52b48cda800243963bc0"
          }
        },
        "source_sha256": {
          "CornfieldLabs_Collatz_Singularity_Exclusion.py": "7ff560950dc8eff3692fd843bd0a1e02b2bf59c973de44b84efc1c51cc96e29b",
          "CornfieldLabs_Collatz_Arithmetic_Transport.py": "38f6dbc3e7cf36bc73451c1eb0e55130a6f7401cee20b045a0d776180ed8330e",
          "CornfieldLabs_Collatz_Spectral_Carry_Closure.py": "571d84fbea440bfc92ad2db942e7ab9d8d2a544d88a22c2151062188b5510029",
          "CornfieldLabs_Ramanujan_Protocol.py": "c7b4ab96aec44b17946a09d80f23a3cb2a4a85e7689daee8babdc1c901ee9629",
          "agent_gi_conjecture_generator.py": "d27a5eb1e6ce177bcdab1807fb70ca68a733eb82657d8137883db8e1187ac0ce"
        },
        "proof_status": "OPEN; critical positive-integer extinction is not limit avoidance; general cycles remain open."
      },
      "sha256": "3e647eb2f1e06a8e8e36adfbbf6d085a2d7aefca27bf2230657ad97c93903046"
    }
  ],
  "pin": "3e647eb2f1e06a8e8e36adfbbf6d085a2d7aefca27bf2230657ad97c93903046"
}
"""

# ========================================================================
# COLLATZ_INFINITY_RESULTS.txt
FILES['COLLATZ_INFINITY_RESULTS.txt'] = r"""Altered ledger rejected
{
  "critical_word_checks": 81117,
  "cantor_prefix_checks": 2046,
  "dense_rational_witnesses": 728,
  "large_density_witnesses": 256,
  "record_seeds": 16384,
  "record_checks": 41622,
  "excluded_neighborhood_checks": 66365,
  "large_record_seeds": 256,
  "lift_steps": 5456,
  "cycle_words": 9840,
  "positive_rational_cycles": 9021,
  "integral_cycle_words": 8,
  "cycle_phase_checks": 67858,
  "GI_verified": 4,
  "GI_forgery_rejections": 4
}
Critical sets:
[
  {
    "R": 1,
    "words": 1,
    "residues": 1,
    "modulus": 3,
    "min_positive_residue": 2,
    "density": "1/3"
  },
  {
    "R": 2,
    "words": 2,
    "residues": 2,
    "modulus": 9,
    "min_positive_residue": 2,
    "density": "2/9"
  },
  {
    "R": 3,
    "words": 3,
    "residues": 3,
    "modulus": 27,
    "min_positive_residue": 17,
    "density": "1/9"
  },
  {
    "R": 4,
    "words": 7,
    "residues": 6,
    "modulus": 81,
    "min_positive_residue": 20,
    "density": "2/27"
  },
  {
    "R": 5,
    "words": 12,
    "residues": 10,
    "modulus": 243,
    "min_positive_residue": 20,
    "density": "10/243"
  },
  {
    "R": 6,
    "words": 30,
    "residues": 22,
    "modulus": 729,
    "min_positive_residue": 161,
    "density": "22/729"
  },
  {
    "R": 7,
    "words": 85,
    "residues": 50,
    "modulus": 2187,
    "min_positive_residue": 161,
    "density": "50/2187"
  },
  {
    "R": 8,
    "words": 173,
    "residues": 104,
    "modulus": 6561,
    "min_positive_residue": 161,
    "density": "104/6561"
  },
  {
    "R": 9,
    "words": 476,
    "residues": 254,
    "modulus": 19683,
    "min_positive_residue": 161,
    "density": "254/19683"
  },
  {
    "R": 10,
    "words": 961,
    "residues": 538,
    "modulus": 59049,
    "min_positive_residue": 182,
    "density": "538/59049"
  },
  {
    "R": 11,
    "words": 2652,
    "residues": 1302,
    "modulus": 177147,
    "min_positive_residue": 182,
    "density": "434/59049"
  },
  {
    "R": 12,
    "words": 8045,
    "residues": 3202,
    "modulus": 531441,
    "min_positive_residue": 206,
    "density": "3202/531441"
  },
  {
    "R": 13,
    "words": 17637,
    "residues": 7553,
    "modulus": 1594323,
    "min_positive_residue": 206,
    "density": "7553/1594323"
  },
  {
    "R": 14,
    "words": 51033,
    "residues": 19206,
    "modulus": 4782969,
    "min_positive_residue": 233,
    "density": "2134/531441"
  }
]
GI {'reserve_affine_step': 'PROVED', 'null_set_does_not_exclude_limit': 'DISPROVED', 'cycle_separate_obligation': 'DISPROVED', 'conditional_both_cases': 'PROVED'}
PIN 3e647eb2f1e06a8e8e36adfbbf6d085a2d7aefca27bf2230657ad97c93903046
elapsed_seconds 5.015671626000312

PASS 3e647eb2f1e06a8e8e36adfbbf6d085a2d7aefca27bf2230657ad97c93903046
elapsed_seconds 5.241661891999684
"""

# ========================================================================
# COLLATZ_MEMORY_COLLAPSE_EVIDENCE.json
FILES['COLLATZ_MEMORY_COLLAPSE_EVIDENCE.json'] = r"""{
  "rows": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "seed": 20261203,
        "counts": {
          "small_states_reaching_one": 15,
          "actual_starts": 1280,
          "memory_steps": 122880,
          "independent_memory_replays": 3840,
          "integer_interval_checks": 7469,
          "positive_lower_bounds": 1843,
          "constructed_actual_segments": 192,
          "constructed_operations": 16128,
          "cycle_words": 5460,
          "positive_rational_words": 5332,
          "primitive_rational_cycles": 5240,
          "integral_primitive_words": 1,
          "cyclic_interval_checks": 20960,
          "positive_cyclic_lower_bounds": 1222,
          "GI_verified": 3,
          "GI_tamper_rejections": 3
        },
        "examples": [
          {
            "length": 8,
            "start_bits": 18,
            "C_bit_length_difference": 1
          },
          {
            "length": 16,
            "start_bits": 36,
            "C_bit_length_difference": 5
          },
          {
            "length": 32,
            "start_bits": 69,
            "C_bit_length_difference": 11
          },
          {
            "length": 64,
            "start_bits": 150,
            "C_bit_length_difference": 14
          },
          {
            "length": 128,
            "start_bits": 297,
            "C_bit_length_difference": 31
          },
          {
            "length": 256,
            "start_bits": 563,
            "C_bit_length_difference": 93
          }
        ],
        "exponents_display": {
          "kappa": 1.0526808586079717,
          "burst": 0.05268085860797167,
          "finite_span": 1.0123692896011804
        },
        "GI": {
          "memory_transport_algebra": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "algebra",
              "variables": [
                "q",
                "n",
                "P",
                "M"
              ],
              "relation": "=",
              "expression": "(- (* q (+ (* 3 n P) M 1)) (+ (* 3 n q P) (* q (+ M 1))))"
            },
            "scope": "Specified polynomial identity or inequality over real assignments.",
            "verdict": "PROVED",
            "evidence": {
              "variables": [
                "q",
                "n",
                "P",
                "M"
              ],
              "relation": "=",
              "expression": "(- (* q (+ (* 3 n P) M 1)) (+ (* 3 n q P) (* q (+ M 1))))",
              "mode": "identity"
            },
            "sha256": "9191780f8310a5e20b01316b97b18975dce2580581b0bf6d866e78168811412d"
          },
          "necessary_growth_not_convergence": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(implies Diverges HasBursts)",
                "(implies Cycle HasSpan)"
              ],
              "goal": "(and (not Diverges) (not Cycle))"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "DISPROVED",
            "evidence": {
              "axioms": [
                "(implies Diverges HasBursts)",
                "(implies Cycle HasSpan)"
              ],
              "goal": "(and (not Diverges) (not Cycle))",
              "kind": "countermodel",
              "evidence": {
                "size": 1,
                "functions": {},
                "predicates": {
                  "Cycle": [
                    0
                  ],
                  "Diverges": [
                    1
                  ],
                  "HasBursts": [
                    1
                  ],
                  "HasSpan": [
                    0
                  ]
                }
              }
            },
            "sha256": "77b240bc3415f41a7b5be4fa1ac86e2900432d112f11f5c1e96540e070152906"
          },
          "conditional_two_case_closure": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(implies Diverges HasBursts)",
                "(implies Cycle HasSpan)",
                "(not HasBursts)",
                "(not HasSpan)"
              ],
              "goal": "(and (not Diverges) (not Cycle))"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "PROVED",
            "evidence": {
              "axioms": [
                "(implies Diverges HasBursts)",
                "(implies Cycle HasSpan)",
                "(not HasBursts)",
                "(not HasSpan)"
              ],
              "goal": "(and (not Diverges) (not Cycle))",
              "kind": "tableau",
              "evidence": [
                {
                  "index": 0,
                  "term": null,
                  "children": [
                    1,
                    12
                  ]
                },
                {
                  "index": 1,
                  "term": null,
                  "children": [
                    2,
                    9
                  ]
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    3
                  ]
                },
                {
                  "index": 3,
                  "term": null,
                  "children": [
                    4
                  ]
                },
                {
                  "index": 4,
                  "term": null,
                  "children": [
                    5,
                    7
                  ]
                },
                {
                  "index": 9,
                  "term": null,
                  "children": [
                    6
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 9,
                  "term": null,
                  "children": [
                    8
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    10
                  ]
                },
                {
                  "index": 3,
                  "term": null,
                  "children": [
                    11
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 1,
                  "term": null,
                  "children": [
                    13,
                    15
                  ]
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    14
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    16
                  ]
                },
                {
                  "close": true
                }
              ]
            },
            "sha256": "b69a6abd53b2fc3512f1b133a9fc444321e6858eceda6e69b75e0176879c96ab"
          }
        },
        "source_sha256": {
          "CornfieldLabs_Collatz_Spectral_Memory_Collapse.py": "9ff1d47ef2b8a637e7e08e48863ec190d54c6ec2590f44eeb6cfb0dd57fe311d",
          "CornfieldLabs_Ramanujan_Protocol.py": "c7b4ab96aec44b17946a09d80f23a3cb2a4a85e7689daee8babdc1c901ee9629",
          "CornfieldLabs_Collatz_Spectral_Carry_Closure.py": "571d84fbea440bfc92ad2db942e7ab9d8d2a544d88a22c2151062188b5510029",
          "CornfieldLabs_Collatz_Adaptive_Equilibrium.py": "43548aeb8e79850c5edab7458a37812d25e2a02ee02df077424798f5bb9f888b",
          "agent_gi_conjecture_generator.py": "d27a5eb1e6ce177bcdab1807fb70ca68a733eb82657d8137883db8e1187ac0ce"
        },
        "proof_status": "OPEN: interval packing and necessary memory bursts do not exclude all divergence or all cycles"
      },
      "sha256": "2ba466395f08b039933f32dbe1e8dcfa052204e7dfad870390171f196f09ead4"
    }
  ],
  "pin": "2ba466395f08b039933f32dbe1e8dcfa052204e7dfad870390171f196f09ead4"
}
"""

# ========================================================================
# COLLATZ_MEMORY_COLLAPSE_RESULTS.txt
FILES['COLLATZ_MEMORY_COLLAPSE_RESULTS.txt'] = r"""Altered ledger rejected
{
  "small_states_reaching_one": 15,
  "actual_starts": 1280,
  "memory_steps": 122880,
  "independent_memory_replays": 3840,
  "integer_interval_checks": 7469,
  "positive_lower_bounds": 1843,
  "constructed_actual_segments": 192,
  "constructed_operations": 16128,
  "cycle_words": 5460,
  "positive_rational_words": 5332,
  "primitive_rational_cycles": 5240,
  "integral_primitive_words": 1,
  "cyclic_interval_checks": 20960,
  "positive_cyclic_lower_bounds": 1222,
  "GI_verified": 3,
  "GI_tamper_rejections": 3
}
EXAMPLES [{"length": 8, "start_bits": 18, "C_bit_length_difference": 1}, {"length": 16, "start_bits": 36, "C_bit_length_difference": 5}, {"length": 32, "start_bits": 69, "C_bit_length_difference": 11}, {"length": 64, "start_bits": 150, "C_bit_length_difference": 14}, {"length": 128, "start_bits": 297, "C_bit_length_difference": 31}, {"length": 256, "start_bits": 563, "C_bit_length_difference": 93}]
EXPONENTS {'kappa': 1.0526808586079717, 'burst': 0.05268085860797167, 'finite_span': 1.0123692896011804}
GI {'memory_transport_algebra': 'PROVED', 'necessary_growth_not_convergence': 'DISPROVED', 'conditional_two_case_closure': 'PROVED'}
PIN 2ba466395f08b039933f32dbe1e8dcfa052204e7dfad870390171f196f09ead4
elapsed_seconds 7.6359084379992055
PASS 2ba466395f08b039933f32dbe1e8dcfa052204e7dfad870390171f196f09ead4
elapsed_seconds 7.544036900999345
"""

# ========================================================================
# COLLATZ_OMEGA_EVIDENCE.json
FILES['COLLATZ_OMEGA_EVIDENCE.json'] = r"""{"ledger":[{"index":0,"payload":{"claim":"Every positive integer reaches 1","depth":4096,"protocol_sha256":"c7b4ab96aec44b17946a09d80f23a3cb2a4a85e7689daee8babdc1c901ee9629","source_sha256":"7b6e582d503c4763bffdecf056bd33b892f8a41f233ae86273115a43d0754ebe","status":"OPEN"},"previous":"0000000000000000000000000000000000000000000000000000000000000000","sha256":"7293fe2f8a8c4c4363d684d8ac9485ab2c66592effb166b0e2698ac5aee85aea"},{"index":1,"payload":[{"classes":256,"depth":8,"intercept_threshold":24,"states":3,"survivors":19},{"classes":65536,"depth":16,"intercept_threshold":24,"states":6,"survivors":2114},{"classes":4294967296,"depth":32,"intercept_threshold":108,"states":12,"survivors":41347483},{"classes":18446744073709551616,"depth":64,"intercept_threshold":281,"states":24,"survivors":27542195013871668},{"classes":340282366920938463463374607431768211456,"depth":128,"intercept_threshold":867,"states":48,"survivors":23744222584883638495407855640356220},{"classes":115792089237316195423570985008687907853269984665640564039457584007913129639936,"depth":256,"intercept_threshold":4862,"states":95,"survivors":37933744616918826336506027646167154052909131283110018145640477926649259},{"classes":13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096,"depth":512,"intercept_threshold":72058,"states":189,"survivors":216575877842068579252774563873376110060670600279372676877936670935168739015965096487919664140901867108237457933687104032378773550823354554447547},{"classes":179769313486231590772930519078902473361797697894230657273430081157732675805500963132708477322407536021120113879871393357658789768814416622492847430639474124377767893424865485276302219601246094119453082952085005768838150682342462881473913110540827237163350510684586298239947245938479716304835356329624224137216,"depth":1024,"intercept_threshold":72058,"states":378,"survivors":20740706295224043998838568701022038763745833512045089997941765336635294792079700756514165616343982363324158543706953119252570689868290676403007508773420741300861646860791815599936398118240552390404522174408707672194992409109086687852340155297715005741706689646409085055597906075933685490132},{"classes":32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230656,"depth":2048,"intercept_threshold":238670,"states":756,"survivors":511569926758965711551767643480172952579724344464385945590988383063594371075906813925563889707710794307301917184881193380740053073729529577578368060089885188632757729157555196997906177343913936949890315299579608149793678895755382855382112157752101645474990956913123458917185188692979205352757476088818290331643760179272354930614543661298603027533584665862794747379953751218708097551420955415784333440198746646793079473963340341083172620035407152849138336598686271573590079205127498587161092290134921154624348484587879478474646397667523012910121949731057292725178280200173650406003027},{"classes":1044388881413152506691752710716624382579964249047383780384233483283953907971557456848826811934997558340890106714439262837987573438185793607263236087851365277945956976543709998340361590134383718314428070011855946226376318839397712745672334684344586617496807908705803704071284048740118609114467977783598029006686938976881787785946905630190260940599579453432823469303026696443059025015972399867714215541693835559885291486318237914434496734087811872639496475100189041349008417061675093668333850551032972088269550769983616369411933015213796825837188091833656751221318492846368125550225998300412344784862595674492194617023806505913245610825731835380087608622102834270197698202313169017678006675195485079921636419370285375124784014907159135459982790513399611551794271106831134090584272884279791554849782954323534517065223269061394905987693002122963395687782878948440616007412945674919823050571642377154816321380631045902916136926708342856440730447899971901781465763473223850267253059899795996090799469201774624817718449867455659250178329070473119433165550807568221846571746373296884912819520317457002440926616910874148385078411929804522981857338977648103126085903001302413467189726673216491511131602920781738033436090243804708340403154190336,"depth":4096,"intercept_threshold":620858,"states":1512,"survivors":830919469840081816503547178170857852113238768986394886405227435115114481247993310125152394409017073048021626808910883835849989080849164705293149755325252873560184158466298058911730557614030885637889149256971310494202245664454241259083299017670808264609316977718096705005927808377006014267138525916707000695888689173700367085591510459620366857822615989368069993471995064674029048391850482107725378425749453588795242319376734722174693621205070256528178145527862358329945956325910708004262761624033050362785826212644247728820273081871261835501615979670347908016874733331928519673985962593128852138289690750237679731469147996905679584634512619746984890184343869080430186538354218326190603395033694347794779999046457055911495400196835368856282579998755104659181248335083876226238490451077759956362616874112364971225165296501719673180879366663842590134515250224166076834060868231621920864339145316530950238792424751187980664565856297164541165299323610325971105449425485755248694498644527476170815527084126632633136418202863427593930720469110919811300665803696344555655754334729889934374786219297481558188770949882927952730245311621070456311528457204930659734482355947667719}],"previous":"7293fe2f8a8c4c4363d684d8ac9485ab2c66592effb166b0e2698ac5aee85aea","sha256":"15f27ed654cd0f60d3165698c15e00ed9c359e967c7d0349072cf88ccfd620cf"},{"index":2,"payload":{"max_first_descent_steps":176,"record_start":626331,"verified_through":1000000},"previous":"15f27ed654cd0f60d3165698c15e00ed9c359e967c7d0349072cf88ccfd620cf","sha256":"d5552d87c2a87443a67725f0ec6eec70be1456b5942af703d33f58d88a29238f"},{"index":3,"payload":[{"claim":"No uniform finite first-descent horizon","end":5,"k":1,"start":3},{"claim":"No uniform finite first-descent horizon","end":6560,"k":8,"start":255},{"claim":"No uniform finite first-descent horizon","end":1853020188851840,"k":32,"start":4294967295},{"claim":"No uniform finite first-descent horizon","end":11790184577738583171520872861412518665678211592275841109096960,"k":128,"start":340282366920938463463374607431768211455},{"claim":"No uniform finite first-descent horizon","end":373391848741020043532959754184866588225409776783734007750636931722079040617265251229993688938803977220468765065431475158108727054592160858581351336982809187314191748594262580938807019951956404285571818041046681288797402925517668012340617298396574731619152386723046235125934896058590588284654793540505936202376547807442730582144527058988756251452817793413352141920744623027518729185432862375737063985485319476416926263819972887006907013899256524297198527698749274196276811060702333710356480,"k":1024,"start":179769313486231590772930519078902473361797697894230657273430081157732675805500963132708477322407536021120113879871393357658789768814416622492847430639474124377767893424865485276302219601246094119453082952085005768838150682342462881473913110540827237163350510684586298239947245938479716304835356329624224137215}],"previous":"d5552d87c2a87443a67725f0ec6eec70be1456b5942af703d33f58d88a29238f","sha256":"ba3e615c12c2a3ef39b7071fae4a1aed6872711710f0bdd1888c24d71c59855a"}],"pin":"ba3e615c12c2a3ef39b7071fae4a1aed6872711710f0bdd1888c24d71c59855a"}
"""

# ========================================================================
# COLLATZ_OMEGA_RESULTS.txt
FILES['COLLATZ_OMEGA_RESULTS.txt'] = r"""depth | remaining fraction | finite boundary | compressed states
8 7.421875000000e-02 24 3
16 3.225708007812e-02 24 6
32 9.626961080357e-03 108 12
64 1.493065383453e-03 281 24
128 6.977799878299e-05 867 48
256 3.276022124376e-07 4862 95
512 1.615296691105e-11 72058 189
1024 1.153740084612e-19 72058 378
2048 1.582974380826e-35 238670 756
4096 7.956035195585e-67 620858 1512
finite: {'verified_through': 1000000, 'max_first_descent_steps': 176, 'record_start': 626331} 
ledger pin: ba3e615c12c2a3ef39b7071fae4a1aed6872711710f0bdd1888c24d71c59855a 
seconds: 10.192 
COLLATZ: OPEN
PASS: ledger, independent recurrence, exhaustive controls, finite induction, obstruction. COLLATZ: OPEN
PASS: tampered ledger rejected.
PASS: altered mathematical count rejected even without hash check.
Remaining coefficient-survivor count at depth 4096 has 1167 decimal digits.
"""

# ========================================================================
# COLLATZ_PERSISTENT_EVIDENCE.json
FILES['COLLATZ_PERSISTENT_EVIDENCE.json'] = r"""{"ledger":[{"index":0,"payload":{"depth":2048,"limit":16777216,"sources":{"CornfieldLabs_Collatz_Omega.py":"7b6e582d503c4763bffdecf056bd33b892f8a41f233ae86273115a43d0754ebe","CornfieldLabs_Collatz_Persistent_Descent.py":"929394d79caf76652a9c2f5898ba88416ce021d0a37f3ec9064fe217276ebdcc","CornfieldLabs_Ramanujan_Protocol.py":"c7b4ab96aec44b17946a09d80f23a3cb2a4a85e7689daee8babdc1c901ee9629"},"status":"OPEN"},"previous":"0000000000000000000000000000000000000000000000000000000000000000","sha256":"d75fb294e721591a36f78e0b34383d39d72e04f100466a45b8ca478bfa8a19e3"},{"index":1,"payload":[{"classes":768,"depth":8,"states":5,"survivors":57,"threshold":24},{"classes":196608,"depth":16,"states":11,"survivors":6342,"threshold":24},{"classes":12884901888,"depth":32,"states":23,"survivors":124042449,"threshold":108},{"classes":55340232221128654848,"depth":64,"states":47,"survivors":82626585041615004,"threshold":281},{"classes":1020847100762815390390123822295304634368,"depth":128,"states":95,"survivors":71232667754650915486223566921068660,"threshold":867},{"classes":347376267711948586270712955026063723559809953996921692118372752023739388919808,"depth":256,"states":189,"survivors":113801233850756479009518082938501462158727393849330054436921433779947777,"threshold":4862},{"classes":40223423789827791298722074994617538382438097461777180133170684331165292090220640930405622894500710283070095574559458152561261648435839709839300947018252288,"depth":512,"states":377,"survivors":649727633526205737758323691620128330182011800838118030633810012805506217047895289463758992422705601324712373801061312097136320652470063663342641,"threshold":72058},{"classes":539307940458694772318791557236707420085393093682691971820290243473198027416502889398125431967222608063360341639614180072976369306443249867478542291918422373133303680274596455828906658803738282358359248856255017306514452047027388644421739331622481711490051532053758894719841737815439148914506068988872672411648,"depth":1024,"states":755,"survivors":62222118885672131996515706103066116291237500536135269993825296009905884376239102269542496849031947089972475631120859357757712069604872029209022526320262223902584940582375446799809194354721657171213566523226123016584977227327260063557020465893145017225120068939227255166793718227801056470396,"threshold":72058},{"classes":96951018213933021902144630066009855881332308009146452096391036282573965416603672679591604234568740391066153882765694058482358677451472763285264457159344849361892632101902988275250593251168956320388172915152202704830376655927859268485514283015428511411744937556108915128662727674623197425822657197371791156565743000169005027262054924359693708484568528105978966174233416977993078578125380942450775778592531350177830811155385572072795053456904937713211092839699861693681377054132460629175471305180793970409035627741970093805137991805058995914646575499168312006630806406299688813935955435814856444580667560833178788691968,"depth":2048,"states":1511,"survivors":1534709780276897134655302930440518857739173033393157836772965149190783113227720441776691669123132382921905751554643580142220159221188588732735104180269655565898273187472665590993718532031741810849670945898738824449381036687266148566146336473256304936424972870739370376751555566078937616058272428266454870994931280537817064791843630983895809082600753997588384242139861253656124292654262866247353000320596239940379238421890021023249517860106221458547415009796058814720770237615382495761483276870404763463873045453763638435423939193002569038730365849193171878175534840600520951218009081,"threshold":238670}],"previous":"d75fb294e721591a36f78e0b34383d39d72e04f100466a45b8ca478bfa8a19e3","sha256":"f9ea15fffcd6b1d5510876a32cebb3cbb5afa1097ec388c70bf3cc25846a9335"},{"index":2,"payload":[{"classes":768,"depth":8,"states":5,"survivors":36,"threshold":24},{"classes":196608,"depth":16,"states":11,"survivors":3712,"threshold":24},{"classes":12884901888,"depth":32,"states":23,"survivors":69025764,"threshold":108},{"classes":55340232221128654848,"depth":64,"states":47,"survivors":44357482748950014,"threshold":281},{"classes":1020847100762815390390123822295304634368,"depth":128,"states":94,"survivors":36793145040100941344805565637568218,"threshold":867},{"classes":347376267711948586270712955026063723559809953996921692118372752023739388919808,"depth":256,"states":189,"survivors":59807841151893886584617177284593746484991135010027892319277570974522158,"threshold":4862},{"classes":40223423789827791298722074994617538382438097461777180133170684331165292090220640930405622894500710283070095574559458152561261648435839709839300947018252288,"depth":512,"states":377,"survivors":346745477189739589910059530130013685433726673559089085860249217406840140447210584923153570942272660829328732509609738464017352732289865037525352,"threshold":72058},{"classes":539307940458694772318791557236707420085393093682691971820290243473198027416502889398125431967222608063360341639614180072976369306443249867478542291918422373133303680274596455828906658803738282358359248856255017306514452047027388644421739331622481711490051532053758894719841737815439148914506068988872672411648,"depth":1024,"states":755,"survivors":33073239345570719155113745015370534815162542175425495648750151079083248617058527506604628417189355354143967694504684865065787682588461682775265490882328046013800254728684048930801162392000768366566701384960188994998190951063723922472445953077445078630952088784212802879493462642375890352888,"threshold":72058},{"classes":96951018213933021902144630066009855881332308009146452096391036282573965416603672679591604234568740391066153882765694058482358677451472763285264457159344849361892632101902988275250593251168956320388172915152202704830376655927859268485514283015428511411744937556108915128662727674623197425822657197371791156565743000169005027262054924359693708484568528105978966174233416977993078578125380942450775778592531350177830811155385572072795053456904937713211092839699861693681377054132460629175471305180793970409035627741970093805137991805058995914646575499168312006630806406299688813935955435814856444580667560833178788691968,"depth":2048,"states":1511,"survivors":813941528532919061290983883337238711701297735607232021437685345724493696169265275152189614228129646797132517931111124091280659126952110496194151360597767155488104556879533447161209450492632638424970971597278037873992924960785784764212679626142931766580781689931961572260778836482649608828038724544284124774268266185565448009697165458444920214138306503475394276467639561887446264191486090902700952036677950506880557910073208350676731086976321976053192872669755553944481197222565133819391092680979438160299728909050215476694839212685636451196003711830444441841873337684617540226114344,"threshold":238670}],"previous":"f9ea15fffcd6b1d5510876a32cebb3cbb5afa1097ec388c70bf3cc25846a9335","sha256":"3234929b8ccc209ce4384bf99323d213828679d7a10c692799746eefe11fb09b"},{"index":3,"payload":[{"bridge":false,"forward_leaves":410235,"forward_starts":16777215,"limit":16777216,"max_depth":287,"nodes":6080690},{"bridge":true,"bridge_leaves":71494,"bridge_starts":6076372,"forward_leaves":153680,"forward_starts":10700843,"limit":16777216,"max_depth":287,"nodes":3293494}],"previous":"3234929b8ccc209ce4384bf99323d213828679d7a10c692799746eefe11fb09b","sha256":"0f906c40d5d895cbb529d2668a407da44c6adc89df11eb7e55ae8ead20cdadd9"},{"index":4,"payload":[{"end":6560,"k":8,"n":255},{"end":1853020188851840,"k":32,"n":4294967295},{"end":11790184577738583171520872861412518665678211592275841109096960,"k":128,"n":340282366920938463463374607431768211455},{"end":19323349832288915105454068722019581055401465761603328550184537628902466746415537000017939429786029354390082329294586119505153509101332940884098040478728639542560550133727399482778062322407372338121043399668242276591791504658985882995272436541440,"k":512,"n":13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084095},{"end":373391848741020043532959754184866588225409776783734007750636931722079040617265251229993688938803977220468765065431475158108727054592160858581351336982809187314191748594262580938807019951956404285571818041046681288797402925517668012340617298396574731619152386723046235125934896058590588284654793540505936202376547807442730582144527058988756251452817793413352141920744623027518729185432862375737063985485319476416926263819972887006907013899256524297198527698749274196276811060702333710356480,"k":1024,"n":179769313486231590772930519078902473361797697894230657273430081157732675805500963132708477322407536021120113879871393357658789768814416622492847430639474124377767893424865485276302219601246094119453082952085005768838150682342462881473913110540827237163350510684586298239947245938479716304835356329624224137215}],"previous":"0f906c40d5d895cbb529d2668a407da44c6adc89df11eb7e55ae8ead20cdadd9","sha256":"4026450c7818d18398e421d885ccf662380f2389d7d2098bdb6540d5e84bb4f7"}],"pin":"4026450c7818d18398e421d885ccf662380f2389d7d2098bdb6540d5e84bb4f7"}
"""

# ========================================================================
# COLLATZ_PERSISTENT_RESULTS.txt
FILES['COLLATZ_PERSISTENT_RESULTS.txt'] = r"""depth | forward survivors | bidirectional survivors | survivor ratio
8 7.421875000000e-02 4.687500000000e-02 0.63157895
16 3.225708007812e-02 1.888020833333e-02 0.58530432
32 9.626961080357e-03 5.357104353607e-03 0.55646889
64 1.493065383453e-03 8.015413193733e-04 0.53684275
128 6.977799878299e-05 3.604177845302e-05 0.51652067
256 3.276022124376e-07 1.721701990347e-07 0.52554651
512 1.615296691105e-11 8.620486386279e-12 0.53367820
1024 1.153740084612e-19 6.132533356998e-20 0.53153509
2048 1.582974380826e-35 8.395389172055e-36 0.53035534
coverage [{"limit": 16777216, "bridge": false, "max_depth": 287, "nodes": 6080690, "forward_starts": 16777215, "forward_leaves": 410235}, {"limit": 16777216, "bridge": true, "max_depth": 287, "nodes": 3293494, "bridge_starts": 6076372, "bridge_leaves": 71494, "forward_starts": 10700843, "forward_leaves": 153680}]
PASS independent recurrence, exhaustive residue controls, independent interval coverage, barriers
pin 4026450c7818d18398e421d885ccf662380f2389d7d2098bdb6540d5e84bb4f7 seconds 29.457 COLLATZ OPEN
PASS: exact replay. COLLATZ OPEN
PASS: modified ledger rejected
PASS: false mathematical count rejected even without ledger check
"""

# ========================================================================
# COLLATZ_POPULATION_EVIDENCE.json
FILES['COLLATZ_POPULATION_EVIDENCE.json'] = r"""{
  "GI": {
    "bad_need_not_be_record_minimum": {
      "claim": {
        "axioms": [
          "(forall ?x (implies (RecordBad ?x) (Bad ?x)))"
        ],
        "goal": "(forall ?x (implies (Bad ?x) (RecordBad ?x)))",
        "kind": "logic"
      },
      "evidence": {
        "axioms": [
          "(forall ?x (implies (RecordBad ?x) (Bad ?x)))"
        ],
        "evidence": {
          "functions": {},
          "predicates": {
            "Bad": [
              1
            ],
            "RecordBad": [
              0
            ]
          },
          "size": 1
        },
        "goal": "(forall ?x (implies (Bad ?x) (RecordBad ?x)))",
        "kind": "countermodel"
      },
      "schema": "agent-gi11-v1",
      "scope": "Classical first-order consequence of exactly the supplied axioms.",
      "sha256": "8c750fde810374ef97c8a47b503f541ccb0fe7d0ccfd4c8b9c9fb081b412d3ff",
      "verdict": "DISPROVED"
    },
    "critical_mass_conditional": {
      "claim": {
        "axioms": [
          "(implies Counterexample InfiniteCriticalMass)",
          "(not InfiniteCriticalMass)"
        ],
        "goal": "(not Counterexample)",
        "kind": "logic"
      },
      "evidence": {
        "axioms": [
          "(implies Counterexample InfiniteCriticalMass)",
          "(not InfiniteCriticalMass)"
        ],
        "evidence": [
          {
            "children": [
              1,
              4
            ],
            "index": 0,
            "term": null
          },
          {
            "children": [
              2
            ],
            "index": 1,
            "term": null
          },
          {
            "children": [
              3
            ],
            "index": 2,
            "term": null
          },
          {
            "close": true
          },
          {
            "children": [
              5
            ],
            "index": 1,
            "term": null
          },
          {
            "close": true
          }
        ],
        "goal": "(not Counterexample)",
        "kind": "tableau"
      },
      "schema": "agent-gi11-v1",
      "scope": "Classical first-order consequence of exactly the supplied axioms.",
      "sha256": "2838aa2336b520c9762d736eb1448a6cb077b6e6c5cd35954f081f3e7610bfac",
      "verdict": "PROVED"
    }
  },
  "counts": {
    "GI_reports_verified": 2,
    "artificial_population_majorants": 160,
    "finite_shell_starts": 1398016,
    "local_injection_checks": 1980,
    "parity_word_checks": 8190,
    "unit_factorizations": 100000
  },
  "entropy_exponent": 0.9499555271883305,
  "shells": [
    {
      "binomial_upper": 93,
      "k": 8,
      "no_descent_within_k": 19,
      "starts": 256,
      "threshold": 5
    },
    {
      "binomial_upper": 386,
      "k": 10,
      "no_descent_within_k": 64,
      "starts": 1024,
      "threshold": 6
    },
    {
      "binomial_upper": 1586,
      "k": 12,
      "no_descent_within_k": 226,
      "starts": 4096,
      "threshold": 7
    },
    {
      "binomial_upper": 6476,
      "k": 14,
      "no_descent_within_k": 734,
      "starts": 16384,
      "threshold": 8
    },
    {
      "binomial_upper": 14893,
      "k": 16,
      "no_descent_within_k": 2114,
      "starts": 65536,
      "threshold": 10
    },
    {
      "binomial_upper": 63004,
      "k": 18,
      "no_descent_within_k": 7495,
      "starts": 262144,
      "threshold": 11
    },
    {
      "binomial_upper": 263950,
      "k": 20,
      "no_descent_within_k": 27328,
      "starts": 1048576,
      "threshold": 12
    }
  ],
  "source_sha256": "3f925beb5b6cc0c7c5197066d9e65b9443fe542ef047d5cca8875bc8024c5232",
  "status": "OPEN"
}
"""

# ========================================================================
# COLLATZ_POPULATION_RESULTS.txt
FILES['COLLATZ_POPULATION_RESULTS.txt'] = r"""{
  "status": "OPEN",
  "counts": {
    "unit_factorizations": 100000,
    "artificial_population_majorants": 160,
    "local_injection_checks": 1980,
    "finite_shell_starts": 1398016,
    "parity_word_checks": 8190,
    "GI_reports_verified": 2
  },
  "shells": [
    {
      "k": 8,
      "starts": 256,
      "no_descent_within_k": 19,
      "binomial_upper": 93,
      "threshold": 5
    },
    {
      "k": 10,
      "starts": 1024,
      "no_descent_within_k": 64,
      "binomial_upper": 386,
      "threshold": 6
    },
    {
      "k": 12,
      "starts": 4096,
      "no_descent_within_k": 226,
      "binomial_upper": 1586,
      "threshold": 7
    },
    {
      "k": 14,
      "starts": 16384,
      "no_descent_within_k": 734,
      "binomial_upper": 6476,
      "threshold": 8
    },
    {
      "k": 16,
      "starts": 65536,
      "no_descent_within_k": 2114,
      "binomial_upper": 14893,
      "threshold": 10
    },
    {
      "k": 18,
      "starts": 262144,
      "no_descent_within_k": 7495,
      "binomial_upper": 63004,
      "threshold": 11
    },
    {
      "k": 20,
      "starts": 1048576,
      "no_descent_within_k": 27328,
      "binomial_upper": 263950,
      "threshold": 12
    }
  ],
  "entropy_exponent": 0.9499555271883305,
  "source_sha256": "3f925beb5b6cc0c7c5197066d9e65b9443fe542ef047d5cca8875bc8024c5232"
}
GI {'critical_mass_conditional': 'PROVED', 'bad_need_not_be_record_minimum': 'DISPROVED'}
seconds 0.5585781809995751
"""

# ========================================================================
# COLLATZ_PSI_EVIDENCE.json
FILES['COLLATZ_PSI_EVIDENCE.json'] = r"""{
  "rows": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "version": "collatz-omega-psi-1",
        "seed": 20261203,
        "counts": {
          "small_seed_descent": 31,
          "uniform_seed_controls": 32768,
          "first_descent_controls": 19984,
          "clipped_certificate_sufficient": 19294,
          "non_descent_prefixes": 49191,
          "random_segment_controls": 512,
          "formal_word_prefix_steps": 7194,
          "forced_nonzero_digits": 8,
          "cycle_words": 21844,
          "nonpositive_denominators": 451,
          "positive_denominators": 21393,
          "local_difference_certificates": 49878,
          "trivial_cycle_words": 7,
          "theta_swap_exclusions": 368,
          "local_gcd_exclusions": 16634,
          "additional_exclusions": 16266,
          "altered_local_certificates_rejected": 20
        },
        "formal_complexity": {
          "stages": [
            {
              "stage": 1,
              "blocks": 6,
              "valuations": 12,
              "distinct_aligned_factors": 2,
              "forced_digit_index": 10,
              "least_seed_bits": 18,
              "coefficient_numerator_bits": 20,
              "coefficient_denominator_bits": 19,
              "stage_start": 3
            },
            {
              "stage": 2,
              "blocks": 15,
              "valuations": 30,
              "distinct_aligned_factors": 4,
              "forced_digit_index": 28,
              "least_seed_bits": 46,
              "coefficient_numerator_bits": 48,
              "coefficient_denominator_bits": 46,
              "stage_start": 6
            },
            {
              "stage": 3,
              "blocks": 40,
              "valuations": 80,
              "distinct_aligned_factors": 8,
              "forced_digit_index": 78,
              "least_seed_bits": 120,
              "coefficient_numerator_bits": 127,
              "coefficient_denominator_bits": 121,
              "stage_start": 15
            },
            {
              "stage": 4,
              "blocks": 105,
              "valuations": 210,
              "distinct_aligned_factors": 16,
              "forced_digit_index": 208,
              "least_seed_bits": 316,
              "coefficient_numerator_bits": 333,
              "coefficient_denominator_bits": 316,
              "stage_start": 40
            },
            {
              "stage": 5,
              "blocks": 266,
              "valuations": 532,
              "distinct_aligned_factors": 32,
              "forced_digit_index": 530,
              "least_seed_bits": 799,
              "coefficient_numerator_bits": 844,
              "coefficient_denominator_bits": 799,
              "stage_start": 105
            },
            {
              "stage": 6,
              "blocks": 651,
              "valuations": 1302,
              "distinct_aligned_factors": 64,
              "forced_digit_index": 1300,
              "least_seed_bits": 1954,
              "coefficient_numerator_bits": 2064,
              "coefficient_denominator_bits": 1954,
              "stage_start": 266
            },
            {
              "stage": 7,
              "blocks": 1548,
              "valuations": 3096,
              "distinct_aligned_factors": 128,
              "forced_digit_index": 3094,
              "least_seed_bits": 4644,
              "coefficient_numerator_bits": 4908,
              "coefficient_denominator_bits": 4645,
              "stage_start": 651
            },
            {
              "stage": 8,
              "blocks": 3597,
              "valuations": 7194,
              "distinct_aligned_factors": 256,
              "forced_digit_index": 7192,
              "least_seed_bits": 10792,
              "coefficient_numerator_bits": 11403,
              "coefficient_denominator_bits": 10792,
              "stage_start": 1548
            }
          ],
          "valuations": 7194,
          "forced_nonzero_digits": 8,
          "least_seed_bits": 10792,
          "mean_valuation": "3/2",
          "max_run_length": 2
        },
        "local_cycle_examples": [
          {
            "word": [
              1,
              2,
              3
            ],
            "denominator": 37,
            "gcd": 1,
            "certificates": [
              {
                "shift": 1,
                "start": 2,
                "span": 3,
                "core_u": [
                  3,
                  1,
                  2
                ],
                "core_v": [
                  1,
                  2,
                  3
                ],
                "difference": 26,
                "normalized": 13
              },
              {
                "shift": 2,
                "start": 2,
                "span": 3,
                "core_u": [
                  3,
                  1,
                  2
                ],
                "core_v": [
                  2,
                  3,
                  1
                ],
                "difference": 4,
                "normalized": 1
              }
            ]
          },
          {
            "word": [
              1,
              2,
              4
            ],
            "denominator": 101,
            "gcd": 1,
            "certificates": [
              {
                "shift": 1,
                "start": 2,
                "span": 3,
                "core_u": [
                  4,
                  1,
                  2
                ],
                "core_v": [
                  1,
                  2,
                  4
                ],
                "difference": 66,
                "normalized": 11
              },
              {
                "shift": 2,
                "start": 2,
                "span": 3,
                "core_u": [
                  4,
                  1,
                  2
                ],
                "core_v": [
                  2,
                  4,
                  1
                ],
                "difference": 4,
                "normalized": 1
              }
            ]
          },
          {
            "word": [
              1,
              3,
              2
            ],
            "denominator": 37,
            "gcd": 1,
            "certificates": [
              {
                "shift": 1,
                "start": 2,
                "span": 3,
                "core_u": [
                  2,
                  1,
                  3
                ],
                "core_v": [
                  1,
                  3,
                  2
                ],
                "difference": 2,
                "normalized": 1
              },
              {
                "shift": 2,
                "start": 2,
                "span": 3,
                "core_u": [
                  2,
                  1,
                  3
                ],
                "core_v": [
                  3,
                  2,
                  1
                ],
                "difference": 36,
                "normalized": 1
              }
            ]
          },
          {
            "word": [
              1,
              3,
              4
            ],
            "denominator": 229,
            "gcd": 1,
            "certificates": [
              {
                "shift": 1,
                "start": 2,
                "span": 3,
                "core_u": [
                  4,
                  1,
                  3
                ],
                "core_v": [
                  1,
                  3,
                  4
                ],
                "difference": 58,
                "normalized": 29
              },
              {
                "shift": 2,
                "start": 2,
                "span": 3,
                "core_u": [
                  4,
                  1,
                  3
                ],
                "core_v": [
                  3,
                  4,
                  1
                ],
                "difference": 72,
                "normalized": 1
              }
            ]
          },
          {
            "word": [
              1,
              4,
              2
            ],
            "denominator": 101,
            "gcd": 1,
            "certificates": [
              {
                "shift": 1,
                "start": 2,
                "span": 3,
                "core_u": [
                  2,
                  1,
                  4
                ],
                "core_v": [
                  1,
                  4,
                  2
                ],
                "difference": 18,
                "normalized": 1
              },
              {
                "shift": 2,
                "start": 2,
                "span": 3,
                "core_u": [
                  2,
                  1,
                  4
                ],
                "core_v": [
                  4,
                  2,
                  1
                ],
                "difference": 92,
                "normalized": 23
              }
            ]
          }
        ],
        "uniform_clipped_counts": [
          16384,
          8192,
          4096,
          4096
        ],
        "exact_tv_bound": "11/120",
        "scope": "Exact conditional contraction and local rearrangement theorems; finite tests only. Universal Collatz OPEN."
      },
      "sha256": "3674bc9c85acac1eb61069291b607f9aa0576edb490fb1fcf2926155fcf4836f"
    }
  ],
  "pin": "3674bc9c85acac1eb61069291b607f9aa0576edb490fb1fcf2926155fcf4836f"
}
"""

# ========================================================================
# COLLATZ_PSI_RESULTS.txt
FILES['COLLATZ_PSI_RESULTS.txt'] = r"""{
  "version": "collatz-omega-psi-1",
  "seed": 20261203,
  "counts": {
    "small_seed_descent": 31,
    "uniform_seed_controls": 32768,
    "first_descent_controls": 19984,
    "clipped_certificate_sufficient": 19294,
    "non_descent_prefixes": 49191,
    "random_segment_controls": 512,
    "formal_word_prefix_steps": 7194,
    "forced_nonzero_digits": 8,
    "cycle_words": 21844,
    "nonpositive_denominators": 451,
    "positive_denominators": 21393,
    "local_difference_certificates": 49878,
    "trivial_cycle_words": 7,
    "theta_swap_exclusions": 368,
    "local_gcd_exclusions": 16634,
    "additional_exclusions": 16266,
    "altered_local_certificates_rejected": 20
  },
  "formal_complexity": {
    "stages": [
      {
        "stage": 1,
        "blocks": 6,
        "valuations": 12,
        "distinct_aligned_factors": 2,
        "forced_digit_index": 10,
        "least_seed_bits": 18,
        "coefficient_numerator_bits": 20,
        "coefficient_denominator_bits": 19,
        "stage_start": 3
      },
      {
        "stage": 2,
        "blocks": 15,
        "valuations": 30,
        "distinct_aligned_factors": 4,
        "forced_digit_index": 28,
        "least_seed_bits": 46,
        "coefficient_numerator_bits": 48,
        "coefficient_denominator_bits": 46,
        "stage_start": 6
      },
      {
        "stage": 3,
        "blocks": 40,
        "valuations": 80,
        "distinct_aligned_factors": 8,
        "forced_digit_index": 78,
        "least_seed_bits": 120,
        "coefficient_numerator_bits": 127,
        "coefficient_denominator_bits": 121,
        "stage_start": 15
      },
      {
        "stage": 4,
        "blocks": 105,
        "valuations": 210,
        "distinct_aligned_factors": 16,
        "forced_digit_index": 208,
        "least_seed_bits": 316,
        "coefficient_numerator_bits": 333,
        "coefficient_denominator_bits": 316,
        "stage_start": 40
      },
      {
        "stage": 5,
        "blocks": 266,
        "valuations": 532,
        "distinct_aligned_factors": 32,
        "forced_digit_index": 530,
        "least_seed_bits": 799,
        "coefficient_numerator_bits": 844,
        "coefficient_denominator_bits": 799,
        "stage_start": 105
      },
      {
        "stage": 6,
        "blocks": 651,
        "valuations": 1302,
        "distinct_aligned_factors": 64,
        "forced_digit_index": 1300,
        "least_seed_bits": 1954,
        "coefficient_numerator_bits": 2064,
        "coefficient_denominator_bits": 1954,
        "stage_start": 266
      },
      {
        "stage": 7,
        "blocks": 1548,
        "valuations": 3096,
        "distinct_aligned_factors": 128,
        "forced_digit_index": 3094,
        "least_seed_bits": 4644,
        "coefficient_numerator_bits": 4908,
        "coefficient_denominator_bits": 4645,
        "stage_start": 651
      },
      {
        "stage": 8,
        "blocks": 3597,
        "valuations": 7194,
        "distinct_aligned_factors": 256,
        "forced_digit_index": 7192,
        "least_seed_bits": 10792,
        "coefficient_numerator_bits": 11403,
        "coefficient_denominator_bits": 10792,
        "stage_start": 1548
      }
    ],
    "valuations": 7194,
    "forced_nonzero_digits": 8,
    "least_seed_bits": 10792,
    "mean_valuation": "3/2",
    "max_run_length": 2
  },
  "local_cycle_examples": [
    {
      "word": [
        1,
        2,
        3
      ],
      "denominator": 37,
      "gcd": 1,
      "certificates": [
        {
          "shift": 1,
          "start": 2,
          "span": 3,
          "core_u": [
            3,
            1,
            2
          ],
          "core_v": [
            1,
            2,
            3
          ],
          "difference": 26,
          "normalized": 13
        },
        {
          "shift": 2,
          "start": 2,
          "span": 3,
          "core_u": [
            3,
            1,
            2
          ],
          "core_v": [
            2,
            3,
            1
          ],
          "difference": 4,
          "normalized": 1
        }
      ]
    },
    {
      "word": [
        1,
        2,
        4
      ],
      "denominator": 101,
      "gcd": 1,
      "certificates": [
        {
          "shift": 1,
          "start": 2,
          "span": 3,
          "core_u": [
            4,
            1,
            2
          ],
          "core_v": [
            1,
            2,
            4
          ],
          "difference": 66,
          "normalized": 11
        },
        {
          "shift": 2,
          "start": 2,
          "span": 3,
          "core_u": [
            4,
            1,
            2
          ],
          "core_v": [
            2,
            4,
            1
          ],
          "difference": 4,
          "normalized": 1
        }
      ]
    },
    {
      "word": [
        1,
        3,
        2
      ],
      "denominator": 37,
      "gcd": 1,
      "certificates": [
        {
          "shift": 1,
          "start": 2,
          "span": 3,
          "core_u": [
            2,
            1,
            3
          ],
          "core_v": [
            1,
            3,
            2
          ],
          "difference": 2,
          "normalized": 1
        },
        {
          "shift": 2,
          "start": 2,
          "span": 3,
          "core_u": [
            2,
            1,
            3
          ],
          "core_v": [
            3,
            2,
            1
          ],
          "difference": 36,
          "normalized": 1
        }
      ]
    },
    {
      "word": [
        1,
        3,
        4
      ],
      "denominator": 229,
      "gcd": 1,
      "certificates": [
        {
          "shift": 1,
          "start": 2,
          "span": 3,
          "core_u": [
            4,
            1,
            3
          ],
          "core_v": [
            1,
            3,
            4
          ],
          "difference": 58,
          "normalized": 29
        },
        {
          "shift": 2,
          "start": 2,
          "span": 3,
          "core_u": [
            4,
            1,
            3
          ],
          "core_v": [
            3,
            4,
            1
          ],
          "difference": 72,
          "normalized": 1
        }
      ]
    },
    {
      "word": [
        1,
        4,
        2
      ],
      "denominator": 101,
      "gcd": 1,
      "certificates": [
        {
          "shift": 1,
          "start": 2,
          "span": 3,
          "core_u": [
            2,
            1,
            4
          ],
          "core_v": [
            1,
            4,
            2
          ],
          "difference": 18,
          "normalized": 1
        },
        {
          "shift": 2,
          "start": 2,
          "span": 3,
          "core_u": [
            2,
            1,
            4
          ],
          "core_v": [
            4,
            2,
            1
          ],
          "difference": 92,
          "normalized": 23
        }
      ]
    }
  ],
  "uniform_clipped_counts": [
    16384,
    8192,
    4096,
    4096
  ],
  "exact_tv_bound": "11/120",
  "scope": "Exact conditional contraction and local rearrangement theorems; finite tests only. Universal Collatz OPEN."
}
PIN 3674bc9c85acac1eb61069291b607f9aa0576edb490fb1fcf2926155fcf4836f
Altered ledger rejected
elapsed_seconds 3.1832732839998243
PASS 3674bc9c85acac1eb61069291b607f9aa0576edb490fb1fcf2926155fcf4836f
elapsed_seconds 1.714809454000033
"""

# ========================================================================
# COLLATZ_RECURSIVE_RESULTS.json
FILES['COLLATZ_RECURSIVE_RESULTS.json'] = r"""{
  "status": "OPEN",
  "runs": [
    {
      "J": 4,
      "K": 2,
      "modulus": 144,
      "counts": {
        "forward": 117,
        "unresolved": 18,
        "single_inverse": 9
      },
      "covered": 126,
      "unresolved_fraction": 0.125,
      "first_unresolved_residues": [
        7,
        15,
        27,
        31,
        39,
        43,
        55,
        63,
        75,
        79,
        87,
        91
      ],
      "example_certificates": [],
      "certificate_stream_sha256": "4197eeb75587fb2527d80782d61d59b3b7e0f67ab831703092a9ddda8272e3c9",
      "seconds": 0.0009
    },
    {
      "J": 8,
      "K": 3,
      "modulus": 6912,
      "counts": {
        "forward": 6399,
        "unresolved": 270,
        "collective": 57,
        "single_inverse": 186
      },
      "covered": 6642,
      "unresolved_fraction": 0.0390625,
      "first_unresolved_residues": [
        27,
        63,
        91,
        111,
        127,
        159,
        223,
        231,
        255,
        303,
        327,
        367
      ],
      "example_certificates": [
        [
          31,
          6912,
          0,
          "EOO"
        ],
        [
          103,
          6912,
          0,
          "EOO"
        ],
        [
          283,
          6912,
          0,
          "EOO"
        ],
        [
          319,
          6912,
          0,
          "EOO"
        ],
        [
          463,
          6912,
          0,
          "EOO"
        ],
        [
          679,
          6912,
          0,
          "EOO"
        ],
        [
          751,
          6912,
          0,
          "EOO"
        ],
        [
          859,
          6912,
          0,
          "EOO"
        ]
      ],
      "certificate_stream_sha256": "846eb435e75f7b512a9c0a10da61e6a8753f7cfc034b5629389a0ee2e5e9d918",
      "seconds": 0.0313
    },
    {
      "J": 10,
      "K": 4,
      "modulus": 82944,
      "counts": {
        "forward": 77760,
        "unresolved": 2565,
        "collective": 576,
        "single_inverse": 2043
      },
      "covered": 80379,
      "unresolved_fraction": 0.030924479166666668,
      "first_unresolved_residues": [
        27,
        63,
        91,
        111,
        127,
        159,
        223,
        231,
        255,
        303,
        327,
        415
      ],
      "example_certificates": [
        [
          31,
          82944,
          0,
          "EOO"
        ],
        [
          103,
          82944,
          0,
          "EOO"
        ],
        [
          283,
          82944,
          0,
          "EOO"
        ],
        [
          319,
          82944,
          0,
          "EOO"
        ],
        [
          463,
          82944,
          0,
          "EOO"
        ],
        [
          679,
          82944,
          0,
          "EOO"
        ],
        [
          751,
          82944,
          0,
          "EOO"
        ],
        [
          859,
          82944,
          0,
          "EOO"
        ]
      ],
      "certificate_stream_sha256": "bc4e5abbeecf51b74954cb7c8fcb1f3bea7a55272efc9f980223b19ace16358c",
      "seconds": 0.434
    },
    {
      "J": 12,
      "K": 5,
      "modulus": 995328,
      "counts": {
        "forward": 940410,
        "unresolved": 23085,
        "collective": 9072,
        "single_inverse": 22761
      },
      "covered": 972243,
      "unresolved_fraction": 0.023193359375,
      "first_unresolved_residues": [
        27,
        63,
        91,
        111,
        127,
        159,
        255,
        303,
        327,
        415,
        447,
        495
      ],
      "example_certificates": [
        [
          31,
          995328,
          0,
          "EOO"
        ],
        [
          103,
          995328,
          0,
          "EOO"
        ],
        [
          223,
          995328,
          7,
          "OEOOO"
        ],
        [
          283,
          995328,
          0,
          "EOO"
        ],
        [
          319,
          995328,
          0,
          "EOO"
        ],
        [
          679,
          995328,
          0,
          "EOO"
        ],
        [
          751,
          995328,
          0,
          "EOO"
        ],
        [
          859,
          995328,
          0,
          "EOO"
        ]
      ],
      "certificate_stream_sha256": "7257f1aa97cf738ec365a008b3e2b70357720456eeadfc814c57147caf2f61cd",
      "seconds": 5.4296
    }
  ],
  "compressed_progression": {
    "n": "128*t+95",
    "m": "96*t+71",
    "meeting": "243*t+182",
    "j": 7,
    "k": 5,
    "word": "OEOOO"
  },
  "adaptive_examples": [
    {
      "n": 27,
      "m": 23,
      "j": 59,
      "k": 0,
      "word": ""
    },
    {
      "n": 63,
      "m": 61,
      "j": 54,
      "k": 0,
      "word": ""
    },
    {
      "n": 91,
      "m": 61,
      "j": 45,
      "k": 0,
      "word": ""
    },
    {
      "n": 626331,
      "m": 597017,
      "j": 176,
      "k": 0,
      "word": ""
    }
  ],
  "source_sha256": "f26d3b8b37a9e75285a1e152d6a669f900f52b1e0233d13a905fb20581725899"
}
"""

# ========================================================================
# COLLATZ_RIGIDITY_EVIDENCE.json
FILES['COLLATZ_RIGIDITY_EVIDENCE.json'] = r"""{
  "status": "OPEN",
  "limit": 1000000,
  "depth": 18,
  "ledger": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "kind": "local_descent",
        "limit": 1000000,
        "verified": 999999,
        "largest_first_descent": 176,
        "seed": 626331
      },
      "sha256": "2f739d650741f2e25ae03d560a58cc5aac72c743049bbbedb9f82ecfb402ba56"
    },
    {
      "index": 1,
      "previous": "2f739d650741f2e25ae03d560a58cc5aac72c743049bbbedb9f82ecfb402ba56",
      "payload": {
        "kind": "cycle_bounds",
        "certificates": [
          {
            "minimum": 1000001,
            "left": [
              1054,
              665
            ],
            "right": [
              3647,
              2301
            ],
            "mediant": [
              4701,
              2966
            ],
            "minimum_odd_steps": 2966,
            "minimum_total_shortcut_steps": 4701
          },
          {
            "minimum": 2361183241434822606848,
            "left": [
              103768467013,
              65470613321
            ],
            "right": [
              10439860591,
              6586818670
            ],
            "mediant": [
              114208327604,
              72057431991
            ],
            "minimum_odd_steps": 72057431991,
            "minimum_total_shortcut_steps": 114208327604
          }
        ]
      },
      "sha256": "a8509848ecd69543d4b810aa021707207e8e66ff334e2667e055a0bd98fe3dc4"
    },
    {
      "index": 2,
      "previous": "a8509848ecd69543d4b810aa021707207e8e66ff334e2667e055a0bd98fe3dc4",
      "payload": {
        "kind": "exhaustive_cycles",
        "depth": 18,
        "counts": {
          "words": 524286,
          "affine_checks": 8190,
          "positive_periodic_words": 18
        },
        "positive_cycle_members": [
          1,
          2
        ]
      },
      "sha256": "54a35ce85f5f847de09ced3abea74e8999ed2452b6bc4bb760ebc146633718be"
    },
    {
      "index": 3,
      "previous": "54a35ce85f5f847de09ced3abea74e8999ed2452b6bc4bb760ebc146633718be",
      "payload": {
        "kind": "audit_counts",
        "counts": {
          "bad_cycle_witnesses_rejected": 8,
          "residue_checks": 8190,
          "binomial_tail_checks": 90,
          "product_and_odd_count_checks": 10000,
          "window_bound_checks": 56410,
          "balanced_prefix_checks": 4096
        }
      },
      "sha256": "aaa9c9f2b50cb16d1572bfad018debd99371c55058c6313720209c2ddf766e2a"
    },
    {
      "index": 4,
      "previous": "aaa9c9f2b50cb16d1572bfad018debd99371c55058c6313720209c2ddf766e2a",
      "payload": {
        "kind": "balanced_path",
        "length": 4096,
        "odd_steps": 2585,
        "least_residue_bits": 4094,
        "multiplier_between_one_and_three": true,
        "universal_exclusion": "Aperiodic bounded prefix multiplier contradicts distinctness."
      },
      "sha256": "0e43b09c4f02712d54c0150693fef24ce916fd06926ba09db04486eb7700aadb"
    },
    {
      "index": 5,
      "previous": "0e43b09c4f02712d54c0150693fef24ce916fd06926ba09db04486eb7700aadb",
      "payload": {
        "kind": "example_envelope",
        "N": 1000000,
        "maximum_bound": 2000000,
        "window": 20,
        "threshold": 13,
        "minimum_odds": 630925,
        "high_windows_lower": 77294,
        "high_windows_upper": 275960,
        "feasible": true
      },
      "sha256": "4a1a627bd44f1828f9204b056aeee9f616f10e182fdaae6a569629b9aa16b94f"
    }
  ],
  "ledger_tip": "4a1a627bd44f1828f9204b056aeee9f616f10e182fdaae6a569629b9aa16b94f",
  "source_sha256": "ef26abeb9a9985ecd2b10edf58c604554ececdbe2add7dac5d717a627f33e854",
  "seconds": 10.446
}
"""

# ========================================================================
# COLLATZ_SPECTRAL_EQUILIBRIUM_EVIDENCE.json
FILES['COLLATZ_SPECTRAL_EQUILIBRIUM_EVIDENCE.json'] = r"""{
  "rows": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "version": "collatz-omega-pi-1",
        "seed": 20261202,
        "counts": {
          "odd_map_identities": 15360,
          "exact_harmonic_windows": 512,
          "coprime_product_checks": 768,
          "expanding_prefix_steps": 8184,
          "expanding_prefix_windows": 10,
          "local_first_descents": 999999,
          "cycle_certificates": 2,
          "malformed_cycle_rejections": 8
        },
        "rotation_peaks": [
          {
            "window": 8,
            "upper_scaled": 786729600695,
            "scale": 1000000000000,
            "maximizing_phase_index": 5
          },
          {
            "window": 16,
            "upper_scaled": 757904788715,
            "scale": 1000000000000,
            "maximizing_phase_index": 1
          },
          {
            "window": 32,
            "upper_scaled": 744279768335,
            "scale": 1000000000000,
            "maximizing_phase_index": 5
          },
          {
            "window": 64,
            "upper_scaled": 731613536328,
            "scale": 1000000000000,
            "maximizing_phase_index": 6
          },
          {
            "window": 128,
            "upper_scaled": 728371910536,
            "scale": 1000000000000,
            "maximizing_phase_index": 5
          },
          {
            "window": 256,
            "upper_scaled": 724513389536,
            "scale": 1000000000000,
            "maximizing_phase_index": 41
          },
          {
            "window": 512,
            "upper_scaled": 723168664234,
            "scale": 1000000000000,
            "maximizing_phase_index": 352
          },
          {
            "window": 1024,
            "upper_scaled": 721960365749,
            "scale": 1000000000000,
            "maximizing_phase_index": 358
          },
          {
            "window": 2048,
            "upper_scaled": 721809277350,
            "scale": 1000000000000,
            "maximizing_phase_index": 52
          }
        ],
        "cycle_certificates": [
          {
            "minimum": 1000001,
            "peak": {
              "window": 1024,
              "upper_scaled": 721960365749,
              "scale": 1000000000000,
              "maximizing_phase_index": 358
            },
            "left": [
              1054,
              665
            ],
            "right": [
              4701,
              2966
            ],
            "mediant": [
              5755,
              3631
            ],
            "minimum_odd_steps": 3631,
            "minimum_total_shortcut_steps": 5755,
            "previous_sigma": 2966
          },
          {
            "minimum": 2361183241434822606848,
            "peak": {
              "window": 1024,
              "upper_scaled": 721960365749,
              "scale": 1000000000000,
              "maximizing_phase_index": 358
            },
            "left": [
              103768467013,
              65470613321
            ],
            "right": [
              10439860591,
              6586818670
            ],
            "mediant": [
              114208327604,
              72057431991
            ],
            "minimum_odd_steps": 72057431991,
            "minimum_total_shortcut_steps": 114208327604,
            "previous_sigma": 72057431991
          }
        ],
        "local_minimum_basis": "fresh first-descent verification through 1000000",
        "external_minimum_basis": "Barina 2025 verification below 2^71; not rerun locally",
        "proof_status": "OPEN: equidistribution is necessary, not a contradiction; longer cycles not excluded"
      },
      "sha256": "d10abd12ae6ef7d8c3d1cb42290bcfd05fd1e12a1da64cd6562cac6bf04a8d2c"
    }
  ],
  "pin": "d10abd12ae6ef7d8c3d1cb42290bcfd05fd1e12a1da64cd6562cac6bf04a8d2c"
}
"""

# ========================================================================
# COLLATZ_SPECTRAL_EQUILIBRIUM_RESULTS.txt
FILES['COLLATZ_SPECTRAL_EQUILIBRIUM_RESULTS.txt'] = r"""{
  "version": "collatz-omega-pi-1",
  "seed": 20261202,
  "counts": {
    "odd_map_identities": 15360,
    "exact_harmonic_windows": 512,
    "coprime_product_checks": 768,
    "expanding_prefix_steps": 8184,
    "expanding_prefix_windows": 10,
    "local_first_descents": 999999,
    "cycle_certificates": 2,
    "malformed_cycle_rejections": 8
  },
  "rotation_peaks": [
    {
      "window": 8,
      "upper_scaled": 786729600695,
      "scale": 1000000000000,
      "maximizing_phase_index": 5
    },
    {
      "window": 16,
      "upper_scaled": 757904788715,
      "scale": 1000000000000,
      "maximizing_phase_index": 1
    },
    {
      "window": 32,
      "upper_scaled": 744279768335,
      "scale": 1000000000000,
      "maximizing_phase_index": 5
    },
    {
      "window": 64,
      "upper_scaled": 731613536328,
      "scale": 1000000000000,
      "maximizing_phase_index": 6
    },
    {
      "window": 128,
      "upper_scaled": 728371910536,
      "scale": 1000000000000,
      "maximizing_phase_index": 5
    },
    {
      "window": 256,
      "upper_scaled": 724513389536,
      "scale": 1000000000000,
      "maximizing_phase_index": 41
    },
    {
      "window": 512,
      "upper_scaled": 723168664234,
      "scale": 1000000000000,
      "maximizing_phase_index": 352
    },
    {
      "window": 1024,
      "upper_scaled": 721960365749,
      "scale": 1000000000000,
      "maximizing_phase_index": 358
    },
    {
      "window": 2048,
      "upper_scaled": 721809277350,
      "scale": 1000000000000,
      "maximizing_phase_index": 52
    }
  ],
  "cycle_certificates": [
    {
      "minimum": 1000001,
      "peak": {
        "window": 1024,
        "upper_scaled": 721960365749,
        "scale": 1000000000000,
        "maximizing_phase_index": 358
      },
      "left": [
        1054,
        665
      ],
      "right": [
        4701,
        2966
      ],
      "mediant": [
        5755,
        3631
      ],
      "minimum_odd_steps": 3631,
      "minimum_total_shortcut_steps": 5755,
      "previous_sigma": 2966
    },
    {
      "minimum": 2361183241434822606848,
      "peak": {
        "window": 1024,
        "upper_scaled": 721960365749,
        "scale": 1000000000000,
        "maximizing_phase_index": 358
      },
      "left": [
        103768467013,
        65470613321
      ],
      "right": [
        10439860591,
        6586818670
      ],
      "mediant": [
        114208327604,
        72057431991
      ],
      "minimum_odd_steps": 72057431991,
      "minimum_total_shortcut_steps": 114208327604,
      "previous_sigma": 72057431991
    }
  ],
  "local_minimum_basis": "fresh first-descent verification through 1000000",
  "external_minimum_basis": "Barina 2025 verification below 2^71; not rerun locally",
  "proof_status": "OPEN: equidistribution is necessary, not a contradiction; longer cycles not excluded"
}
PIN d10abd12ae6ef7d8c3d1cb42290bcfd05fd1e12a1da64cd6562cac6bf04a8d2c
elapsed_seconds 2.3483318479999866
PASS d10abd12ae6ef7d8c3d1cb42290bcfd05fd1e12a1da64cd6562cac6bf04a8d2c
elapsed_seconds 2.3275769140000193
"""

# ========================================================================
# COLLATZ_THETA_EVIDENCE.json
FILES['COLLATZ_THETA_EVIDENCE.json'] = r"""{
  "rows": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "version": "collatz-omega-theta-1",
        "seed": 20261203,
        "counts": {
          "joint_window_checks": 2048,
          "independent_cylinders": 2048,
          "distinct_orbit_repeats": 60068,
          "equal_orbit_repeats": 84022,
          "fibonacci_extinction_controls": 9,
          "mechanical_cycle_certificates": 5021,
          "positive_denominator_exclusions": 2083,
          "binary_cycle_words": 8190,
          "balanced_cycle_words": 474,
          "constant_expanding_word_exclusions": 12,
          "trivial_cycle_word_controls": 12,
          "balanced_primitive_reductions": 450,
          "general_swap_exclusions": 260
        },
        "fibonacci_certificates": [
          {
            "window": 8,
            "first": 0,
            "second": 8,
            "valuation_sum": 11,
            "distinguishing_offset": 11,
            "required_prefix": 20,
            "seed_lower_bound_bits": 8,
            "seed_lower_bound": "0x9f",
            "least_representative_bits": 28
          },
          {
            "window": 16,
            "first": 0,
            "second": 13,
            "valuation_sum": 22,
            "distinguishing_offset": 19,
            "required_prefix": 33,
            "seed_lower_bound_bits": 16,
            "seed_lower_bound": "0xa85e",
            "least_representative_bits": 46
          },
          {
            "window": 32,
            "first": 0,
            "second": 21,
            "valuation_sum": 44,
            "distinguishing_offset": 32,
            "required_prefix": 54,
            "seed_lower_bound_bits": 33,
            "seed_lower_bound": "0x1a472fadb",
            "least_representative_bits": 75
          },
          {
            "window": 64,
            "first": 0,
            "second": 55,
            "valuation_sum": 88,
            "distinguishing_offset": 87,
            "required_prefix": 143,
            "seed_lower_bound_bits": 57,
            "seed_lower_bound": "0x1c62969c8b365a3",
            "least_representative_bits": 198
          },
          {
            "window": 128,
            "first": 0,
            "second": 89,
            "valuation_sum": 177,
            "distinguishing_offset": 142,
            "required_prefix": 232,
            "seed_lower_bound_bits": 126,
            "seed_lower_bound": "0x3d527b60d1aed3cda2f875c28ac909a7",
            "least_representative_bits": 321
          },
          {
            "window": 256,
            "first": 0,
            "second": 233,
            "valuation_sum": 354,
            "distinguishing_offset": 375,
            "required_prefix": 609,
            "seed_lower_bound_bits": 219,
            "seed_lower_bound": "0x683cecc7d23cc6a0f3543b389f72dc3fdf28df93a0af5f3d0319b7e",
            "least_representative_bits": 841
          },
          {
            "window": 512,
            "first": 0,
            "second": 377,
            "valuation_sum": 707,
            "distinguishing_offset": 608,
            "required_prefix": 986,
            "seed_lower_bound_bits": 488,
            "seed_lower_bound": "0xb13021df51d7e3d0b1e12306899f2386a1fa0d34f0c3dd58cc553f475a54a35ca828bcb83577ef469e7765cd45073ee4729e27d23997208ad085056eeb",
            "least_representative_bits": 1364
          },
          {
            "window": 1024,
            "first": 0,
            "second": 987,
            "valuation_sum": 1415,
            "distinguishing_offset": 1595,
            "required_prefix": 2583,
            "seed_lower_bound_bits": 839,
            "seed_lower_bound": "0x63df4af5247b128f2b6c014bb183e95c86e6372f16c9a0a29e16a78f0e1841074601976a7c7ad36e958903efd573e20de7f6da8a7eaa28f1d7e8c77092ead05d5b07c89105090c7b90caf103c59257faa5b154f74ddaa9a974890166278a4d97625f2a090b54daf54f",
            "least_representative_bits": 3571
          },
          {
            "window": 2048,
            "first": 0,
            "second": 1597,
            "valuation_sum": 2830,
            "distinguishing_offset": 2582,
            "required_prefix": 4180,
            "seed_lower_bound_bits": 1897,
            "seed_lower_bound": "0x1c25847fdd20dcf64cc5b61bc5df7eb2a9eb30cf847309a67142ebdfa7b127df6fe1b605bbafacaef3145abb3895e40873992f09dc9e1a06e96ad285f3c36af0e623de47e4532231bd45a1c53725342ee720a87cbd2a3836ba38f75a77c95338e3b4c46854fe7ddc8ab4b3a83c94003fc1964e105e5764c9bc79a08cc8f3434a5daa6dd677b45e213f56831c92f37097d06964466c9bb2f52a62c52add394075987c213549142eab03240760ac1cb3d7dba7dc98d635566202037cf394a4a05b20495f773c1d3f191d203683acdbbb7b740dacadd437cd836cb7740da9151616c1f1f768456102469e5bd1f3e74",
            "least_representative_bits": 5777
          }
        ],
        "cycle_examples": [
          {
            "k": 13,
            "S": 21,
            "rotation": 5,
            "swap": 7,
            "positive_denominator": true,
            "denominator": 502829
          },
          {
            "k": 41,
            "S": 65,
            "rotation": 12,
            "swap": 28,
            "positive_denominator": true,
            "denominator": 420491770248316829
          },
          {
            "k": 53,
            "S": 84,
            "rotation": 12,
            "swap": 40,
            "positive_denominator": false,
            "denominator": -40432553845953101497907
          },
          {
            "k": 106,
            "S": 169,
            "rotation": 69,
            "swap": 36,
            "positive_denominator": true,
            "denominator": 372578625699786033794706470751598998264001078464983
          }
        ],
        "scope": "Finite arithmetic audit of unrestricted scoped theorems. Universal divergence and unbalanced cycles remain OPEN."
      },
      "sha256": "9529388ab1a8eac3216355600f3cb732f90bdfb5bfa072f624f76b553976ea2f"
    }
  ],
  "pin": "9529388ab1a8eac3216355600f3cb732f90bdfb5bfa072f624f76b553976ea2f"
}
"""

# ========================================================================
# COLLATZ_THETA_RESULTS.txt
FILES['COLLATZ_THETA_RESULTS.txt'] = r"""{
  "version": "collatz-omega-theta-1",
  "seed": 20261203,
  "counts": {
    "joint_window_checks": 2048,
    "independent_cylinders": 2048,
    "distinct_orbit_repeats": 60068,
    "equal_orbit_repeats": 84022,
    "fibonacci_extinction_controls": 9,
    "mechanical_cycle_certificates": 5021,
    "positive_denominator_exclusions": 2083,
    "binary_cycle_words": 8190,
    "balanced_cycle_words": 474,
    "constant_expanding_word_exclusions": 12,
    "trivial_cycle_word_controls": 12,
    "balanced_primitive_reductions": 450,
    "general_swap_exclusions": 260
  },
  "fibonacci_certificates": [
    {
      "window": 8,
      "first": 0,
      "second": 8,
      "valuation_sum": 11,
      "distinguishing_offset": 11,
      "required_prefix": 20,
      "seed_lower_bound_bits": 8,
      "seed_lower_bound": "0x9f",
      "least_representative_bits": 28
    },
    {
      "window": 16,
      "first": 0,
      "second": 13,
      "valuation_sum": 22,
      "distinguishing_offset": 19,
      "required_prefix": 33,
      "seed_lower_bound_bits": 16,
      "seed_lower_bound": "0xa85e",
      "least_representative_bits": 46
    },
    {
      "window": 32,
      "first": 0,
      "second": 21,
      "valuation_sum": 44,
      "distinguishing_offset": 32,
      "required_prefix": 54,
      "seed_lower_bound_bits": 33,
      "seed_lower_bound": "0x1a472fadb",
      "least_representative_bits": 75
    },
    {
      "window": 64,
      "first": 0,
      "second": 55,
      "valuation_sum": 88,
      "distinguishing_offset": 87,
      "required_prefix": 143,
      "seed_lower_bound_bits": 57,
      "seed_lower_bound": "0x1c62969c8b365a3",
      "least_representative_bits": 198
    },
    {
      "window": 128,
      "first": 0,
      "second": 89,
      "valuation_sum": 177,
      "distinguishing_offset": 142,
      "required_prefix": 232,
      "seed_lower_bound_bits": 126,
      "seed_lower_bound": "0x3d527b60d1aed3cda2f875c28ac909a7",
      "least_representative_bits": 321
    },
    {
      "window": 256,
      "first": 0,
      "second": 233,
      "valuation_sum": 354,
      "distinguishing_offset": 375,
      "required_prefix": 609,
      "seed_lower_bound_bits": 219,
      "seed_lower_bound": "0x683cecc7d23cc6a0f3543b389f72dc3fdf28df93a0af5f3d0319b7e",
      "least_representative_bits": 841
    },
    {
      "window": 512,
      "first": 0,
      "second": 377,
      "valuation_sum": 707,
      "distinguishing_offset": 608,
      "required_prefix": 986,
      "seed_lower_bound_bits": 488,
      "seed_lower_bound": "0xb13021df51d7e3d0b1e12306899f2386a1fa0d34f0c3dd58cc553f475a54a35ca828bcb83577ef469e7765cd45073ee4729e27d23997208ad085056eeb",
      "least_representative_bits": 1364
    },
    {
      "window": 1024,
      "first": 0,
      "second": 987,
      "valuation_sum": 1415,
      "distinguishing_offset": 1595,
      "required_prefix": 2583,
      "seed_lower_bound_bits": 839,
      "seed_lower_bound": "0x63df4af5247b128f2b6c014bb183e95c86e6372f16c9a0a29e16a78f0e1841074601976a7c7ad36e958903efd573e20de7f6da8a7eaa28f1d7e8c77092ead05d5b07c89105090c7b90caf103c59257faa5b154f74ddaa9a974890166278a4d97625f2a090b54daf54f",
      "least_representative_bits": 3571
    },
    {
      "window": 2048,
      "first": 0,
      "second": 1597,
      "valuation_sum": 2830,
      "distinguishing_offset": 2582,
      "required_prefix": 4180,
      "seed_lower_bound_bits": 1897,
      "seed_lower_bound": "0x1c25847fdd20dcf64cc5b61bc5df7eb2a9eb30cf847309a67142ebdfa7b127df6fe1b605bbafacaef3145abb3895e40873992f09dc9e1a06e96ad285f3c36af0e623de47e4532231bd45a1c53725342ee720a87cbd2a3836ba38f75a77c95338e3b4c46854fe7ddc8ab4b3a83c94003fc1964e105e5764c9bc79a08cc8f3434a5daa6dd677b45e213f56831c92f37097d06964466c9bb2f52a62c52add394075987c213549142eab03240760ac1cb3d7dba7dc98d635566202037cf394a4a05b20495f773c1d3f191d203683acdbbb7b740dacadd437cd836cb7740da9151616c1f1f768456102469e5bd1f3e74",
      "least_representative_bits": 5777
    }
  ],
  "cycle_examples": [
    {
      "k": 13,
      "S": 21,
      "rotation": 5,
      "swap": 7,
      "positive_denominator": true,
      "denominator": 502829
    },
    {
      "k": 41,
      "S": 65,
      "rotation": 12,
      "swap": 28,
      "positive_denominator": true,
      "denominator": 420491770248316829
    },
    {
      "k": 53,
      "S": 84,
      "rotation": 12,
      "swap": 40,
      "positive_denominator": false,
      "denominator": -40432553845953101497907
    },
    {
      "k": 106,
      "S": 169,
      "rotation": 69,
      "swap": 36,
      "positive_denominator": true,
      "denominator": 372578625699786033794706470751598998264001078464983
    }
  ],
  "scope": "Finite arithmetic audit of unrestricted scoped theorems. Universal divergence and unbalanced cycles remain OPEN."
}
PIN 9529388ab1a8eac3216355600f3cb732f90bdfb5bfa072f624f76b553976ea2f
Altered ledger rejected
elapsed_seconds 1.0797150349999356
PASS 9529388ab1a8eac3216355600f3cb732f90bdfb5bfa072f624f76b553976ea2f
elapsed_seconds 1.0551298349998888
"""

# ========================================================================
# COLLATZ_Z_EVIDENCE.json
FILES['COLLATZ_Z_EVIDENCE.json'] = r"""{
  "rows": [
    {
      "index": 0,
      "previous": "0000000000000000000000000000000000000000000000000000000000000000",
      "payload": {
        "version": "collatz-omega-z-1",
        "seed": 20261203,
        "counts": {
          "small_odd_first_descents": 16383,
          "exact_cardinality_bounds": 39,
          "enumerated_low_sum_words": 94002,
          "independent_residue_replays": 1780,
          "positive_inverse_checks": 6144,
          "arbitrary_endpoint_checks": 2048,
          "cylinder_checks": 2048,
          "window_mass_checks": 20480,
          "actual_low_sum_endpoint_checks": 451660,
          "random_orbits": 4096,
          "non_descent_prefix_checks": 9975,
          "negative_rational_lift_controls": 60,
          "lifted_operations": 4380,
          "octave_candidate_words": 8188,
          "primitive_narrow_rational_cycles": 147,
          "gi_verified_reports": 4,
          "gi_tamper_rejections": 4
        },
        "bounds": [
          {
            "R": 1,
            "beta": "8/5",
            "threshold": 1,
            "word_count": 1,
            "haar_density_upper": "1/3",
            "unit_density_upper": "1/2",
            "endpoint_mass_lower": "83/200",
            "unit_tv_lower": "0"
          },
          {
            "R": 2,
            "beta": "8/5",
            "threshold": 3,
            "word_count": 3,
            "haar_density_upper": "1/3",
            "unit_density_upper": "1/2",
            "endpoint_mass_lower": "83/200",
            "unit_tv_lower": "0"
          },
          {
            "R": 4,
            "beta": "8/5",
            "threshold": 6,
            "word_count": 15,
            "haar_density_upper": "5/27",
            "unit_density_upper": "5/18",
            "endpoint_mass_lower": "11/50",
            "unit_tv_lower": "0"
          },
          {
            "R": 8,
            "beta": "8/5",
            "threshold": 12,
            "word_count": 495,
            "haar_density_upper": "55/729",
            "unit_density_upper": "55/486",
            "endpoint_mass_lower": "8/125",
            "unit_tv_lower": "0"
          },
          {
            "R": 16,
            "beta": "8/5",
            "threshold": 25,
            "word_count": 2042975,
            "haar_density_upper": "2042975/43046721",
            "unit_density_upper": "2042975/28697814",
            "endpoint_mass_lower": "8/125",
            "unit_tv_lower": "0"
          },
          {
            "R": 32,
            "beta": "8/5",
            "threshold": 51,
            "word_count": 48459472266975,
            "haar_density_upper": "16153157422325/617673396283947",
            "unit_density_upper": "16153157422325/411782264189298",
            "endpoint_mass_lower": "8/125",
            "unit_tv_lower": "1275113435723759/51472783023662250"
          },
          {
            "R": 64,
            "beta": "8/5",
            "threshold": 102,
            "word_count": 14487312663767496200035362975,
            "haar_density_upper": "1609701407085277355559484775/381520424476945831628649898809",
            "unit_density_upper": "1609701407085277355559484775/254346949651297221085766599206",
            "endpoint_mass_lower": "1/25",
            "unit_tv_lower": "214104414474165287196779479831/6358673741282430527144164980150"
          },
          {
            "R": 128,
            "beta": "8/5",
            "threshold": 204,
            "word_count": 1823798534297480701563585788905558195041901943776655024799,
            "haar_density_upper": "67548093862869655613466140329835488705255627547283519437/436673502879206784130402698570834024654748577491697818855443",
            "unit_density_upper": "67548093862869655613466140329835488705255627547283519437/291115668586137856086935132380556016436499051661131879236962",
            "endpoint_mass_lower": "53/1925",
            "unit_tv_lower": "15299100354379282285551639696034535555376832655011468824642761/560397662028315372967350129832570331640260674447678867531151850"
          },
          {
            "R": 256,
            "beta": "8/5",
            "threshold": 409,
            "word_count": 109050970150875404111440137445790967731079614213625825259129310141682858524000170547313023243255757980295701404117407,
            "haar_density_upper": "12116774461208378234604459716198996414564401579291758362125478904631428724888907838590335915917306442255077933790823/15445383597460525862771087421073478123802094534281015332400536047781785847751826215666863239345512169090185060060988826169",
            "unit_density_upper": "12116774461208378234604459716198996414564401579291758362125478904631428724888907838590335915917306442255077933790823/10296922398307017241847391614048985415868063022854010221600357365187857231834550810444575492897008112726790040040659217446",
            "endpoint_mass_lower": "53/1925",
            "unit_tv_lower": "545713562319434087689810141959642543972909303738222405109971848808065017786935781805973214726903289159618531097132391190363/19821575616741008190556228857044296925546021318993969676580687927986625171281510310105807823826740616999070827078268993583550"
          },
          {
            "R": 512,
            "beta": "8/5",
            "threshold": 819,
            "word_count": 550830165834173682011850179303569854893855790855519101776438445187486345045266114134865520933212417231744669675386758930273092618325841129811188635378620301752587526900244153840776034556847184920680321907958790267476419896088884859295,
            "haar_density_upper": "2266790805901949308690741478615513806147554694878679431178759033693359444630724749526195559395935873381665307306118349507296677441670128106218883273163046509269907518108000633089613310933527509961647415259089671882619011918061254565/79519958157567551874296579102961238911117143051865549589236780365853772618993979423942137571135923269094989009442741232531495922227707575654724446414521150380907613719042796225424124783569433490210055142667663689678154340160435732490833072187",
            "unit_density_upper": "2266790805901949308690741478615513806147554694878679431178759033693359444630724749526195559395935873381665307306118349507296677441670128106218883273163046509269907518108000633089613310933527509961647415259089671882619011918061254565/53013305438378367916197719401974159274078095367910366392824520243902515079329319615961425047423948846063326006295160821687663948151805050436482964276347433587271742479361864150282749855712955660140036761778442459785436226773623821660555381458",
            "endpoint_mass_lower": "53/1925",
            "unit_tv_lower": "2809705183870481198197226709074953095191274977665206631178241667907722159344737008731810384675542837004179722073937806985168366450499563597918600502175063679286537821061606827607084523655281026440381491698086175994880501644960464605741520179649/102050612968878358238680609848800256602600333583227455306187201469512341527708940260725743216291101528671902562118184581748753100192224722090229706231968809655498104272771588489294293472247439645769570766423501735086964736539225856696569109306650"
          },
          {
            "R": 1024,
            "beta": "8/5",
            "threshold": 1638,
            "word_count": 7453996086695900688485529919475200435721722210619021864394060859640906862622482906412418291538198860558654420336474632135199169643038164862917323422644011282811358352735997573490326226625682651541661223784206206966027461360414941679811263718376022153808471681597834901371984276645678605571781221849162181434539749969539799278855760790898363670323668687129046419640569539932547099589568659278633262990850740124122762021282874888323139201688206639822320087390177970089375,
            "haar_density_upper": "30674881015209467853849917364095475044122313623946592034543460327740357459351781507870034121556373911764009960232405893560490410053654999435873758940921857130910939723193405652223564718624208442558276641087268341423981322470843381398400262215539185818141858772007551034452610191957525125809799266868980170512509259133908639007636875682709315515735262086950808311278063950339699998310982136949108078151649136313262395149312242338778350624231303044536296655926658313125/1536591970127654500135636848497393367182756283060633776751592311613493994309733544156352629377794144940200679281611008881105872652642637278112556942316087190593381681457870703451880740543030470310995135971385519706985197224352543260660976536611418648638487188160684095168456362381031227508867463129654058445994023898941278115821099008184182104744106145733959431772611617397196416400958281381634008170721479326818626600082192950645707876128627672004932212752054626322126794488486970001467",
            "unit_density_upper": "30674881015209467853849917364095475044122313623946592034543460327740357459351781507870034121556373911764009960232405893560490410053654999435873758940921857130910939723193405652223564718624208442558276641087268341423981322470843381398400262215539185818141858772007551034452610191957525125809799266868980170512509259133908639007636875682709315515735262086950808311278063950339699998310982136949108078151649136313262395149312242338778350624231303044536296655926658313125/1024394646751769666757091232331595578121837522040422517834394874408995996206489029437568419585196096626800452854407339254070581768428424852075037961544058127062254454305247135634587160362020313540663423980923679804656798149568362173773984357740945765758991458773789396778970908254020818339244975419769372297329349265960852077214066005456121403162737430489306287848407744931464277600638854254422672113814319551212417733388128633763805250752418448003288141834703084214751196325657980000978",
            "endpoint_mass_lower": "133/5125",
            "unit_tv_lower": "136244488017985365521484368697153689139223563940386885270847660973670183318427806735527267825653200623530535356659759823000836329009900300828466697360377858790426827850373351243481526246782497733262466206513781145908186368320341919314035641916473457179144520162275662453626104591246069787549954497047010245769582209669269952392860825664382371706505090381192494265695011880261856325584889870347252899793521048447072658013419284685116323209846411598198275914830082097313388749688387485364449/5250022564602819542130092565699427337874417300457165403901273731346104480558256275867538150374129995212352320878837613677111731563195677366884569552913297901194054078314391570127259196855354106895900047902233858998866090516537856140591669833422347049514831226215670658492225904801856693988630499026318033023812914988049366895722088277962622191209029331257694725223089692773754422703274128053916194583298387699963640883614159248039501910106144546016851726902853306600599881168997147505012250"
          },
          {
            "R": 2048,
            "beta": "8/5",
            "threshold": 3276,
            "word_count": 1929917568740331720893303190161167336721665783946927380209934873591773957478567487947785516590076307840552428155396990013723062270855257751275773462603585082025525987898057976777646744502408234847665052834427876824782341611392248889584615863950756210261490273128147935364558069378373932995031073937398089405893899546407407181394487478452620789731177154993921260626291094589241359121038816495659959234602867410291818859950793975344416493125603974997165728302775323397401845715277402066434778688989239581864003249778047949337856863521858859728981712573977064775550057236448422323861863306114750288224866163385949777640832438048383365230897474443967043026692943990392351324229135921367378667002781636255419580979706629357213667340154264735760932184565203265875743503518263050658904025478023041106166117161601568438781239310452660802553593777181100770348846249265899846385128638123418424125691219187068654823172268201651788426047724909546409375,
            "haar_density_upper": "7942047607984904201207009013008919081159118452456491276584094130007300236537314765217224348107309908808857729034555514459765688357429044243933224125940679349899283900815053402377147096717729361513024908783653814093754492227951641520924345119138914445520536103408016194915876828717588201625642279577769915250592179203322663297919701557418192550334062366230128644552638249338441807082464265414238515368736079877744110534776929939688956761833761213980105877789198861717703068787149802742529953452630615563226350822131884565176365693505592015345603755448465287142181305499787746188731947761789095836316321660024484681649516205960425371320565738452539271714785777738240128906292740417149706448571117844672508563702496417107875174239317961875559391706029643069447504129704786216703308746823140086856650687907825384521733495104743460092813143115971608108431466046361727762901763942894726025208605840276002694745564889718731639613365123084553125/573750916486571158307552625378665461862577086888881426994906519683963984639503405034917705662626726535091389539607325131507280338373503603355386821733487034706935808990654760055124507331239379185255481955999785069143846520853634615080496457370142689857465658504911066673306971353846448214726846512668116010848772740904288483065232404572361049806082276260132497788870224915513649050217986087458201755744914125454931308377972267080006402036804519308459558841960401069042768051751127051420108395038584304430221031152639663511346619014525080483363619793101398302549660993559670596063300825059263065827003720260326437452872287727502569033592100882891915753712876244789470670143252080125100707166044816376284981042804783854584444332563685844557407358756246924532662131623597466383045063371632744107248193201993971133229058449705500371807536753380944042754855016140660435551311789993924161569086576396339269898287791178619640940768066466285501235599693117270969578859347105662957627",
            "unit_density_upper": "7942047607984904201207009013008919081159118452456491276584094130007300236537314765217224348107309908808857729034555514459765688357429044243933224125940679349899283900815053402377147096717729361513024908783653814093754492227951641520924345119138914445520536103408016194915876828717588201625642279577769915250592179203322663297919701557418192550334062366230128644552638249338441807082464265414238515368736079877744110534776929939688956761833761213980105877789198861717703068787149802742529953452630615563226350822131884565176365693505592015345603755448465287142181305499787746188731947761789095836316321660024484681649516205960425371320565738452539271714785777738240128906292740417149706448571117844672508563702496417107875174239317961875559391706029643069447504129704786216703308746823140086856650687907825384521733495104743460092813143115971608108431466046361727762901763942894726025208605840276002694745564889718731639613365123084553125/382500610991047438871701750252443641241718057925920951329937679789309323093002270023278470441751151023394259693071550087671520225582335735570257881155658023137957205993769840036749671554159586123503654637333190046095897680569089743386997638246761793238310439003274044448871314235897632143151231008445410673899181827269525655376821603048240699870721517506754998525913483277009099366811990724972134503829942750303287538918648178053337601357869679538973039227973600712695178701167418034280072263359056202953480687435093109007564412676350053655575746528734265535033107329039780397375533883372842043884669146840217624968581525151668379355728067255261277169141917496526313780095501386750067138110696544250856654028536522569722962888375790563038271572504164616355108087749064977588696708914421829404832128801329314088819372299803666914538357835587296028503236677427106957034207859995949441046057717597559513265525194119079760627178710977523667490399795411513979719239564737108638418",
            "endpoint_mass_lower": "773/30725",
            "unit_tv_lower": "295672972296079670247825452945138934435828646021400713795956474552437067982276840276268563178427347596609462975135312056470867038778048575443655617546605470109340145451176701953559184841837987047812827182116040117594284360427671739150458851986983428142607195645716650628577022118805723308037429792317004862133751990131445836658424059129309414925623027010632784031948292221454067701531602627982757367580735535060816744975400486782751581145217208039938363142202420953970176628660100840959742764503415418606613782902149283998614471166742928295630423056709433993536756032388435575677612305693110952479328639026509722451924423961269687671158812984064675408065316796680771018189440258003532774322775407698484232918214282629471119680366890327665758305786516832803033823326982849049500245823087290821160671178248003282448213541607255356267558220941044890602740314557910866435758853538641258797045821428449418239094277908608197840274729143145612174021560616492276695851540135012082731489/11752331272699932559333036276506330877151787329773921229612335211526528952032494746465231004322804115193788629069623376443707458931017265475396173398507592760913735154158578335129133658501553283644649788732062264166296456235485282365565502435131756097247088238375595015691571129897954747598321572734485242955552361642856175761452843753657195503527918625395047329708691773686104578045298415024768832630174991003068509633275465270688797801720545903834946630279488881897559365593368919103255220291707001835745694121443235774257416579480855398567564812095360308563892222684747252709363278566630571798356459536665686527159667360285010955704744866417902741021885415080770990893434280107895812818451151322107570695026784655954738034745346165049350894065190457837510695996090021436412706381395610708463467157420843175378975213911467665949191044498419670475761946913947861254876036498375546576140123373185016045083261589308725645270065894784414683642533714018767026873635626547662915393050"
          },
          {
            "R": 4096,
            "beta": "8/5",
            "threshold": 6553,
            "word_count": 487903376757159734799865334126024993810266840061549807374062848233585286451796446682414489191563277994179876490496905857942087165610250401573007147514130438127873074678822479357917843553317068275510201219995777787101905690235245154407727811186468282998397497918975772014893214996491968250306871271372776456883551715665669666313212211070520259305678125139492934816606281439042650508769381717439579451648665277645988286035625725112892034031693509323298534280916528921576489148657065357959079585834013730544480534016787443957953147882367904449510462369738929338162612694685505636687086309277408224805106778266144550001860854582185651663105861493588784916963187620342428082536948027891012676413247898153396426649607799629322890112713692787425154217660278445018118504683291177297800711048723293956003034261548276982665562475666413956406337567027925935781322299057551625450865352931194310352791637828697546197314876757322275214232635684718763641183668652900629289913576274952442014562013635175414184903310842553018307526977766945528458321029589476062377962917950491892589354301432616212200491427090903883784106788632175222709639826526125081771367535242287954017298939148368323313499473402313681152015162749071026150632483806027470706325827194541276338928333227996317404269181218139500479297299592255335129660187884812047726775542743067353376297354989883048926971858643541536818238653523834279348891339531155414148638525716042758484408985620676406579515448747234077006495710478153909265760993173419548856885301296709113216188910981037625398326812412804846130026618983600812424701305271471407726042473934420193362081821022373167958293851653233008484815943568241795493496557821850367536535821917192800594379853993777137226124958666209661063702376235365701597246439495305061423591013326888179081499475570903704479331835562833252783589905260167463228045719660229996333740308831283119714729375,
            "haar_density_upper": "487903376757159734799865334126024993810266840061549807374062848233585286451796446682414489191563277994179876490496905857942087165610250401573007147514130438127873074678822479357917843553317068275510201219995777787101905690235245154407727811186468282998397497918975772014893214996491968250306871271372776456883551715665669666313212211070520259305678125139492934816606281439042650508769381717439579451648665277645988286035625725112892034031693509323298534280916528921576489148657065357959079585834013730544480534016787443957953147882367904449510462369738929338162612694685505636687086309277408224805106778266144550001860854582185651663105861493588784916963187620342428082536948027891012676413247898153396426649607799629322890112713692787425154217660278445018118504683291177297800711048723293956003034261548276982665562475666413956406337567027925935781322299057551625450865352931194310352791637828697546197314876757322275214232635684718763641183668652900629289913576274952442014562013635175414184903310842553018307526977766945528458321029589476062377962917950491892589354301432616212200491427090903883784106788632175222709639826526125081771367535242287954017298939148368323313499473402313681152015162749071026150632483806027470706325827194541276338928333227996317404269181218139500479297299592255335129660187884812047726775542743067353376297354989883048926971858643541536818238653523834279348891339531155414148638525716042758484408985620676406579515448747234077006495710478153909265760993173419548856885301296709113216188910981037625398326812412804846130026618983600812424701305271471407726042473934420193362081821022373167958293851653233008484815943568241795493496557821850367536535821917192800594379853993777137226124958666209661063702376235365701597246439495305061423591013326888179081499475570903704479331835562833252783589905260167463228045719660229996333740308831283119714729375/19438347051575930593026637277464327123266958586038369937823081254224453278630252497889372715554605593282381159872094158595095268067402968819922058060551822238741112165184374168564842547377441712304718992557393039038068650790181662446618501807237815659967187794033032803500035732383779283962952457019941126317411288547298348393098492554260561270997109425187315296683000918052454625638849801275961486965984453943973091802013130902022480064009582344873235465674303023321390779804986857735192246409512396859725643331241004565363356447570421115052411463010710895821609990116581002342162299225771869569017520145772647959223587680923278063396420933182948493511315641718579755044437441435175740859842860053607410165012361020931202956648767463066402467873454067221827562969068586208309387212456515799198207666199100272945024205012536374239885475968620882340375145207974046250462049126376560527290449130131440049788901462599304866873205740965010110139132541314345764876189581440737408106418855697237772150397259001202610130643763522631178062380060118593870971595168515254708733434522944375449004769094553723966227387818112951763132792281368178696361699983006097111869296586184614483820710005212223076649640648680453168817055219121408137639068898013300964241873653031196757067256269494984584288619038952494840890585035037799939467208769356259970350911013289050848552248531637772378630974861351496031252497009626563341895925393417896721361397607975167965296260228765252019053692679530118811766299692563834399397255178641804981662398606198713407736666476041324967934194436339007404569332651584643092199985299610486183872564728311389752139542321950489431449936370044181920096335116574849401654651260886859807973366610174486966928282281448812271499242148110214706385942214916820701400716027195159400919830048720354640368632751312692913386133718693853550810552709435439109936878872272169754302271563047123599935593148473062504803871685643230134991892294944498425472696321",
            "unit_density_upper": "487903376757159734799865334126024993810266840061549807374062848233585286451796446682414489191563277994179876490496905857942087165610250401573007147514130438127873074678822479357917843553317068275510201219995777787101905690235245154407727811186468282998397497918975772014893214996491968250306871271372776456883551715665669666313212211070520259305678125139492934816606281439042650508769381717439579451648665277645988286035625725112892034031693509323298534280916528921576489148657065357959079585834013730544480534016787443957953147882367904449510462369738929338162612694685505636687086309277408224805106778266144550001860854582185651663105861493588784916963187620342428082536948027891012676413247898153396426649607799629322890112713692787425154217660278445018118504683291177297800711048723293956003034261548276982665562475666413956406337567027925935781322299057551625450865352931194310352791637828697546197314876757322275214232635684718763641183668652900629289913576274952442014562013635175414184903310842553018307526977766945528458321029589476062377962917950491892589354301432616212200491427090903883784106788632175222709639826526125081771367535242287954017298939148368323313499473402313681152015162749071026150632483806027470706325827194541276338928333227996317404269181218139500479297299592255335129660187884812047726775542743067353376297354989883048926971858643541536818238653523834279348891339531155414148638525716042758484408985620676406579515448747234077006495710478153909265760993173419548856885301296709113216188910981037625398326812412804846130026618983600812424701305271471407726042473934420193362081821022373167958293851653233008484815943568241795493496557821850367536535821917192800594379853993777137226124958666209661063702376235365701597246439495305061423591013326888179081499475570903704479331835562833252783589905260167463228045719660229996333740308831283119714729375/12958898034383953728684424851642884748844639057358913291882054169482968852420168331926248477036403728854920773248062772396730178711601979213281372040367881492494074776789582779043228364918294474869812661704928692692045767193454441631079001204825210439978125196022021869000023821589186189308634971346627417544940859031532232262065661702840374180664739616791543531122000612034969750425899867517307657977322969295982061201342087268014986709339721563248823643782868682214260519869991238490128164273008264573150428887494003043575570965046947410034940975340473930547739993411054001561441532817181246379345013430515098639482391787282185375597613955455298995674210427812386503362958294290117160573228573369071606776674907347287468637765844975377601645248969378147885041979379057472206258141637677199465471777466066848630016136675024249493256983979080588226916763471982697500308032750917707018193632753420960033192600975066203244582137160643340073426088360876230509917459720960491605404279237131491848100264839334135073420429175681754118708253373412395913981063445676836472488956348629583632669846063035815977484925212075301175421861520912119130907799988670731407912864390789742989213806670141482051099760432453635445878036812747605425092712598675533976161249102020797838044837512996656389525746025968329893927056690025199959644805846237506646900607342192700565701499021091848252420649907567664020834998006417708894597283595611931147574265071983445310197506819176834679369128453020079207844199795042556266264836785761203321108265737465808938491110984027549978622796290892671603046221767723095394799990199740324122581709818874259834759694881300326287633290913362787946730890077716566267769767507257906538648911073449657977952188187632541514332828098740143137590628143277880467600477351463439600613220032480236426912421834208461942257422479129235700540368472956959406624585914848113169534847708698082399957062098982041669869247790428820089994594863296332283648464214",
            "endpoint_mass_lower": "773/30725",
            "unit_tv_lower": "10017228180578796232273060410319949910856905991338439974624827873010334907929958869715257221023277691382735822900303862171554596575987317954958574355758548076512739391676631117023710355564409143803737024122966291120306770668882571901923848424509209398077347600858100139686085929718168415629522500373035624584802285327136420412813632935765014084059812956564138658878686660174474979332094133763178322143025470124059166141677038547255162486091607553805903794704904223020544729954262571679878982538434984421437535906249790394336450574820939232519380281449853225020682740156672872227829897201886887843123226696034307037110932541340525380290680543354785436445437808150607059962660999258969266315930930176638204689442108988937796683299058530945783235829725172356950654653018340662910228734286280864241010970853058780353139136037738521676596592221707872224479811191819418369544881630388577232664271053543833295073158806793150731180864386634028184780528334146380998576673292015727904065008261933916292624206989392302398878623533441624098828885226599868260609944174567429992402809031853226660555024614837284388713933554797555792038188301636204688383818479725342258456545076712449501395591475295781907746431144271467062238454935934601606415156933442571029765374235575988875412993522081208110625218613133324970553753780837198853291861880711405785807998882587621385060849213331953527262353105788954121700274908180144543036963987343866098793696543820389506042290141703884974157649887089771127946647738942482239389252752198127575061077252302303293429048086212017271284915017606719510526928544108565236612988134506889506392070378606373954924176274974017258591586271563476080440323018439845283936066332197946168857029667731001431261071602905725424041594381249778102797492426348052803192847978722436270001329730087930921821046568011529899789590722873651184277870945127090319041733525261575159922966631155566003391009163394472903127223805440911292211650840486891002025202790547/398162142106446978313828953566727633908251535037352610893076114357364217990609671998433984456943504569067440758046728681889534740913970811328070155940303158856880447516859930886103191512114597740374994030883934082963106197018887719114902312018254590768327896647776621925025731918327745666507809494625127404068307893743827836251967455819770496700924124725920174993723468804774445581835773429469277791353248231619048830411235631309760466644462945030820106455228640261033154473005480802609187847288178929010046927568253243513859417901067459173323561467336061516079311297554634197975291095807893795005375537652576405698096487664245145665236688781364061642090115394535575315826893592063849758612447916764725118213336528245407473895355586868476810550274584143593767914816421540833537281401817631953576620362644903924157245799340120065680320832757251073272017557676668380696964306271946548133999366348858997019842664958909094689786164260766623756016564887922182417213949926511104576046479560865087032880637188541300130842686422821895297311084898095864457068174368420800617223183811643957113781020286775445908224327141013628614836695230024860297142154651908222508122758407014853343594209940097036020040139287137949074602681071670176685973594594305781417554378659589013573927632586822267568178546647876935990908816801024268760086659625647391726021160588870724881178557423047037555624468410016477040155313747184105786501538475176584509219294336691357155818397019208245523616471719041933661013038702682541280987110242512972041051464783636979635139384984246473093185416037677335003595163813292106005229698887021458666323034184911633422991625227952525187532863313071659663306597637841498577226106660499178399987792731740741372580982065009838027876143333790897902472049702212877367024666623714181728841185497955264216884160856054993175859305671245766899102821331602577768540402233708277133958195849748581738680732991223230306732638360925497265083927174779809415099062975150"
          },
          {
            "R": 1,
            "beta": "13/8",
            "threshold": 1,
            "word_count": 1,
            "haar_density_upper": "1/3",
            "unit_density_upper": "1/2",
            "endpoint_mass_lower": "83/200",
            "unit_tv_lower": "0"
          },
          {
            "R": 2,
            "beta": "13/8",
            "threshold": 3,
            "word_count": 3,
            "haar_density_upper": "1/3",
            "unit_density_upper": "1/2",
            "endpoint_mass_lower": "83/200",
            "unit_tv_lower": "0"
          },
          {
            "R": 4,
            "beta": "13/8",
            "threshold": 6,
            "word_count": 15,
            "haar_density_upper": "5/27",
            "unit_density_upper": "5/18",
            "endpoint_mass_lower": "11/50",
            "unit_tv_lower": "0"
          },
          {
            "R": 8,
            "beta": "13/8",
            "threshold": 13,
            "word_count": 1287,
            "haar_density_upper": "143/729",
            "unit_density_upper": "143/486",
            "endpoint_mass_lower": "11/50",
            "unit_tv_lower": "0"
          },
          {
            "R": 16,
            "beta": "13/8",
            "threshold": 26,
            "word_count": 5311735,
            "haar_density_upper": "5311735/43046721",
            "unit_density_upper": "5311735/28697814",
            "endpoint_mass_lower": "41/275",
            "unit_tv_lower": "0"
          },
          {
            "R": 32,
            "beta": "13/8",
            "threshold": 52,
            "word_count": 125994627894135,
            "haar_density_upper": "41998209298045/617673396283947",
            "unit_density_upper": "41998209298045/411782264189298",
            "endpoint_mass_lower": "19/175",
            "unit_tv_lower": "474176392438787/72061896233127150"
          },
          {
            "R": 64,
            "beta": "13/8",
            "threshold": 104,
            "word_count": 99479546957870140573576159095,
            "haar_density_upper": "33159848985956713524525386365/1144561273430837494885949696427",
            "unit_density_upper": "33159848985956713524525386365/763040848953891663257299797618",
            "endpoint_mass_lower": "89/1025",
            "unit_tv_lower": "33921790346290726667261160963877/782116870177738954838732292558450"
          },
          {
            "R": 128,
            "beta": "13/8",
            "threshold": 208,
            "word_count": 87363337746726945452327564075591630080334486551249083957111,
            "haar_density_upper": "1078559725268233894473179803402365803460919587052457826631/145557834293068928043467566190278008218249525830565939618481",
            "unit_density_upper": "1078559725268233894473179803402365803460919587052457826631/97038556195379285362311710793518672145499683887043959745654",
            "endpoint_mass_lower": "17/225",
            "unit_tv_lower": "156331057459566136100314847524920568966087524332549367187127/2425963904884482134057792769837966803637492097176098993641350"
          },
          {
            "R": 256,
            "beta": "13/8",
            "threshold": 416,
            "word_count": 95102817747384431599255800512939766579135172032816706563833449073938473063333540976665039788262395610864119467178786679,
            "haar_density_upper": "3522326583236460429602066685664435799227228593808026169030868484219943446790131147283890362528236874476448869154769877/5148461199153508620923695807024492707934031511427005110800178682593928615917275405222287746448504056363395020020329608723",
            "unit_density_upper": "3522326583236460429602066685664435799227228593808026169030868484219943446790131147283890362528236874476448869154769877/3432307466102339080615797204682995138622687674284670073866785788395952410611516936814858497632336037575596680013553072482",
            "endpoint_mass_lower": "281/4025",
            "unit_tv_lower": "950301033477230528423890696106122279861085641383914985426217560890277355008505981377157579125510273138974960385460464612517/13815037551061914799478583748849055432956317888995797047313812798293708452711355670679805452970152551241776637054551116740050"
          },
          {
            "R": 512,
            "beta": "13/8",
            "threshold": 832,
            "word_count": 159226689900069326075763014075475967651437591869131872171432602040944372598800377487800743958033093095970749402637721307243204973059362509213027588395817896250212966151865699393125006813602158940356846273043278453842959834447778936338317175,
            "haar_density_upper": "655253867901519860394086477676855833956533299872970667372150625682898652669960401184365201473387214386710902891513256408408250917939763412399290487225588050412399037661998762934670809932519172594061095773840652073427818248756291919087725/79519958157567551874296579102961238911117143051865549589236780365853772618993979423942137571135923269094989009442741232531495922227707575654724446414521150380907613719042796225424124783569433490210055142667663689678154340160435732490833072187",
            "unit_density_upper": "655253867901519860394086477676855833956533299872970667372150625682898652669960401184365201473387214386710902891513256408408250917939763412399290487225588050412399037661998762934670809932519172594061095773840652073427818248756291919087725/53013305438378367916197719401974159274078095367910366392824520243902515079329319615961425047423948846063326006295160821687663948151805050436482964276347433587271742479361864150282749855712955660140036761778442459785436226773623821660555381458",
            "endpoint_mass_lower": "179/2675",
            "unit_tv_lower": "9487628869373091291372837591625588920704145344278795387780368620734848445304056067183926906574945532646850903461598989121199354647967615161002282503412862164086788736380027836209761979756049574378377466927146176557296665178663240996355853616607/141810592047662134175828899400280876058158905109160230100805591652439227837205929972696812001859063163219397066839555198014501061306078509917591929439229384845951911132292986602006355864032156390874598337757333579926041906619443722941985645400150"
          },
          {
            "R": 1024,
            "beta": "13/8",
            "threshold": 1664,
            "word_count": 630907082897144047171062918435794558526333865762210123673289462759436829920128141033806325523753306251319542268671376829500921757209486888317147079310873057094475414160835059077101560253218850804792751628311415193944144036790116454628962292428994149197042320703139876184740538607513049734757113838994535081914884836159911207149178756443855242461298570300222366664574755447095045176258417133885849555580395246787573799108247265084981203576587921377286392830003094168152903249887095,
            "haar_density_upper": "23366928996190520265594922905029428093567920954155930506418128250349512219264005223474308352731603935234057121061902845537071176192943958826561002937439742855350941265216113299151909639008105585362694504752274636812746075436670979801072677497370153673964530396412588006842242170648631471657670882925723521552403142079996711375895509497920564535603650751860087654243509461003520191713274708662438872428903527658799029596601750558703007539873626717677273808518633117338996416662485/13829327731148890501220731636476540304644806547545703990764330804521445948787601897407173664400147304461806113534499079929952853873783735503013012480844784715340435133120836331066926664887274232798956223742469677362866775019172889345948788829502767837746384693446156856516107261429281047579807168166886526013946215090471503042389891073657638942696955311605634885953504556574767747608624532434706073536493313941367639400739736555811370885157649048044389914768491636899141150396382730013203",
            "unit_density_upper": "23366928996190520265594922905029428093567920954155930506418128250349512219264005223474308352731603935234057121061902845537071176192943958826561002937439742855350941265216113299151909639008105585362694504752274636812746075436670979801072677497370153673964530396412588006842242170648631471657670882925723521552403142079996711375895509497920564535603650751860087654243509461003520191713274708662438872428903527658799029596601750558703007539873626717677273808518633117338996416662485/9219551820765927000813821090984360203096537698363802660509553869680963965858401264938115776266764869641204075689666053286635235915855823668675341653896523143560290088747224220711284443258182821865970815828313118241911183346115259563965859219668511891830923128964104571010738174286187365053204778777924350675964143393647668694926594049105092628464636874403756590635669704383178498405749688289804049024328875960911759600493157703874247256771766032029593276512327757932760766930921820008802",
            "endpoint_mass_lower": "1049/16025",
            "unit_tv_lower": "9671309485528420259900611068283954299951682846157695700525735643944825988334529613214399743128044995729670013272694324880687262744167160536513493199297380705122865046097004432437921762068481815032511380366721022380563776405819048409947735009242612079173925737001746092478541535179279761296492479623866744974366953542676052629030697358785702463082357398201037365018912860645715132246220350810777241110938060209817405088662873145821032669137886741124175196283119036560370339153119412172911173/147743317927773980188041482983024372254622016616279937634665600761637447552880880270633305314674907036000295312926898503918329655551589574290522350003691783375553648672174268136898333203212379720402182323648717719826626713121497034512552893995187903066590543141649775750447079242936152524977606579916237719582325397883203890836198669636909109371145805912320199364936607012740435436952138754844109885614870237273610947597902852204584812289767550663274232256110052320872491290068022165641052050"
          },
          {
            "R": 2048,
            "beta": "13/8",
            "threshold": 3328,
            "word_count": 14004714511965978846510555177070612589352543780235120556657843043082040380970665132880696279854092207425518215237762114822901165705686548240566813338311205226509083723946706794512018345938830651802535091833428248687450943620861820910559615633734773728155585880385549517823377464721600338317257542026964537881561248912607968960667037509943848273232735369046811343232866495703570174405299563539368374159876277788259722873186964580623975412526501940223186552839660003093981210563267841646813321540926808594888139147814556728003414349575670142494863454939387711678656618294699099760006032312327281869462542814637422982321233159747370245214927802175672918442777431652982557477349011545091041046381379370044660221284367086018758297258644144904233994253395430133900261247870832427501070661135497929689162131579131467614606447618462963486818516691748272610661850092429863193352610058558907314415735782530556568200673067272786472572832034842578433864185150918128383885175,
            "haar_density_upper": "57632570008090447928026976037327623824496064939239179245505526926263540662430720711443194567300790977059745741719185657707412204550150404282167956124737470067938616147928834545316947925674200213179156756516165632458645858522065106627817348286974377482121752594179216122729948414492182462210936386942240896631939295936658308480111265473019951741698499461097989066801919735405638577799586681231968617941877686371439188778547179344131586059779843375404059888229053510674819796556657784554787331444143245246453247521870603818944091973562428569937709691108591406085006659648967488724304659721511448022479600060236308569223181727355433107880361325825814479188384492399105174803905397304901403483050943909648807494997395415715054721228988250634707795281462675448149223242266800113173130292738674607774329759584903158907845463450464870316125583093614290578855350174608490507623909706003733804179982644158669004941041429106117171081613312109376271046029427646618863725/573750916486571158307552625378665461862577086888881426994906519683963984639503405034917705662626726535091389539607325131507280338373503603355386821733487034706935808990654760055124507331239379185255481955999785069143846520853634615080496457370142689857465658504911066673306971353846448214726846512668116010848772740904288483065232404572361049806082276260132497788870224915513649050217986087458201755744914125454931308377972267080006402036804519308459558841960401069042768051751127051420108395038584304430221031152639663511346619014525080483363619793101398302549660993559670596063300825059263065827003720260326437452872287727502569033592100882891915753712876244789470670143252080125100707166044816376284981042804783854584444332563685844557407358756246924532662131623597466383045063371632744107248193201993971133229058449705500371807536753380944042754855016140660435551311789993924161569086576396339269898287791178619640940768066466285501235599693117270969578859347105662957627",
            "unit_density_upper": "57632570008090447928026976037327623824496064939239179245505526926263540662430720711443194567300790977059745741719185657707412204550150404282167956124737470067938616147928834545316947925674200213179156756516165632458645858522065106627817348286974377482121752594179216122729948414492182462210936386942240896631939295936658308480111265473019951741698499461097989066801919735405638577799586681231968617941877686371439188778547179344131586059779843375404059888229053510674819796556657784554787331444143245246453247521870603818944091973562428569937709691108591406085006659648967488724304659721511448022479600060236308569223181727355433107880361325825814479188384492399105174803905397304901403483050943909648807494997395415715054721228988250634707795281462675448149223242266800113173130292738674607774329759584903158907845463450464870316125583093614290578855350174608490507623909706003733804179982644158669004941041429106117171081613312109376271046029427646618863725/382500610991047438871701750252443641241718057925920951329937679789309323093002270023278470441751151023394259693071550087671520225582335735570257881155658023137957205993769840036749671554159586123503654637333190046095897680569089743386997638246761793238310439003274044448871314235897632143151231008445410673899181827269525655376821603048240699870721517506754998525913483277009099366811990724972134503829942750303287538918648178053337601357869679538973039227973600712695178701167418034280072263359056202953480687435093109007564412676350053655575746528734265535033107329039780397375533883372842043884669146840217624968581525151668379355728067255261277169141917496526313780095501386750067138110696544250856654028536522569722962888375790563038271572504164616355108087749064977588696708914421829404832128801329314088819372299803666914538357835587296028503236677427106957034207859995949441046057717597559513265525194119079760627178710977523667490399795411513979719239564737108638418",
            "endpoint_mass_lower": "691/10675",
            "unit_tv_lower": "264307922194813165032661073058906924410057979554427050873493710356174296485764630722788851627306450701063427511968760997795227623570497966653764623022993981845396797769201984220666643903615502752921918782309958634353889487205114516635875644983499147177479549899782743064461135273873153668718175922787994673918404034221670681913399603878891298422909644109182861349924469723379999551973910135763926931558668289194575159848483875921516071547148449956749181956701725654133061637360459407986201691659257713886091988788506332435809713190662119847821023072430393399656924580153228297140402160682691720372063853331882738883559190857208873677343154954137115901019911799530117486041535097796555360744375082254859766364892501594658558258671608520850296537150802224395665059020543490520831314661774275995573126016367118044404002690323112496695682930678330931055137019769578978029774517311564894877589771270055264045163182742492486847763233577668052939644151861764466569630399105685698882463/4083194022329431409955416183944835870255340268359206155447084731750877024017799232498497671965693537174733722223538797185893478408091433977212502881336649396997693173983493042392302743840653581868401513253531803742073707740075033010656199788284182142818963936359950424491701279468207223128139391015154758943873766006102186371147570612539969471119952199384609609264126433982072135740718000989077535828384638859487594477956569300719378894495258829078537193758618187608021032634962187515939771411357924966528406338369618938655750105320036822773271094194238284586478420737499655741983824205005088818468843142519323146539607780994059949622397117949914133780589969275418399602519477303556966699331685609877894781754627378431792628833411564260433549036481957279590778836721268635759337367661453028896582974954190427898146799300404144312696969894894385104272051531534366766340168905456760283166666135353947804109481447221176444695132739685065150460017816017911733502882353568634715112150"
          },
          {
            "R": 4096,
            "beta": "13/8",
            "threshold": 6656,
            "word_count": 9757855114157981112531816240656070420113338276414484645671293962885585591018743468542975391201377173580576112722536091383262060143039077475051218931903928530186383071991296182015406642152207188734406962397838121063590605196198086352764090130654560337020828980863063220524189519178632218757594128470581622197789003520245983050399564070601282562147598540804482952586753591388671720928203475000002518278119810873063774591950003369010513573672596811719120524036586387682875794726252855645101061670415910279039016156663150518207937803334081079186876749961631842394615825024449745985395367867438817173652411448934376325787113559138771692733134283356630289531747454834625676724846669627712435403706239968618458302613502283759981647489735297487889712121771069421216484499505771260345518259361511680049151979374042308925126412537931471754328452954879968042169530701829963728012490709200343244364346378836406371832532100380344749737326802242689784851045555654706470800237628683531088450523907839865466896789613951809615273508640150592441974829695148806498648674355317784149728642700541369287842889147425307271425178901010599837272018746042488988025252162037216565307657279322922181265427407214608549236035404824125851763095934899952828631557043620876682480663568079633108846544329475769729702778164822583432279766765678583833809461754525529273192577894926408124662892952815168762722711755028636563649077420189217383788314401675071530901838038396775261237264606413828821063024505766774505003234679595496136511607470227153203353875506534595829675222791716863912204336521850808039043932657806591950372229115255190886006439820041283808680967568938439217326157661058159713864639107543965762787303996321328663123282158085089046847669758220212568481833977890191319813407920131203564878095345373805345444555877145043913836861622710331775065881307635549187248596942884495500584776997495661058133367922512019417430844877155417851684485098176375,
            "haar_density_upper": "13385260787596681910194535309541934732665758952557592106544984859925357463674545224338786544857856205185975463268225091060716131883455524657134731045135704430982692828520296545974494708027719051761875119887295090622209334974208623254820425419279232286722673499126286996603826500930908393357467940288863679283661184527086396502605712031003131086622220220582281142094312196692279452576410802469139256897283691183900925366186561548711266904900681497557092625564590380909294642971540268374624227257086296679065865784174417720449846095108478846621230109686737781062573148181686894355823549886747348660702896363421641050462432865759631951622955121202510685228734505945988582612958394551045864751311714634593221265587794627928644235239691766101357629796668133636785301096715735610899202001867642908160702303668096445713479303892910112145855216673360724337681112073840828159139219079835861789251503949021133569043253909986755486608130044228655397600885535877512305624468626452031671399895621179513672012057083610164081307967956310826395027201227913314812961144520326178531863707408150026457946349996468185557510533471893826937273002395120012329252746449982464424290339203460798602558885332255978805536399732269034090210008141152198667533000059836593528780059764169592741901981247566213620991465246670210469519570323290238455157012008951343310277884629528680555093131622517378275339796646129816959738103457049680910546384638786106352403070011518210234893367086987419507631034987334395754462599011790804028136635761628468043009431421858156144959153349405848987934617999795347104312664825523445748110053656042785851860685624199291918629585142576734180145620934236158729581123604312710237019621394130766341732897336193537787171014757503720944419525346900125267233755720344586508749101982680117071940405867139977933932594818532691049473088213491837019545400470349102195589543206441236019387335970524032122676056072915525173778443207375/26664399247703608495235442081569721705441644150944266032679123805520512042016807267337959829293011787767326693926055087236070326567082261755722987737382472206777931639484738228484008981313363117016075435606849161917789644430976217347899179433796729300366512749016505903292230085574457179647397060384007031985475018583399654860217410911194185556923332544838566936465021835462900721040946229459480777731117220773625640331979603432129602282592019677466715316425655724720700658168706252037300749532938815994136684953691364287192532849890838292252964969836366112238148134590646093747822083985969642755853937099825305842556361702226718879830481389825718098095083184799149183874399782489953005294708998701793429581635611825694379913098446451394242068413517238987417781850574192329642506464275055965978336990670919441625547606327210389903820954689466230919581817843585797325736692903122853946900478916504032990108232458983957293378883046591234718983720907152737674727283376461916883547899664879612856173384443074352002922693777122950861539615994675711757162681986989375457796206478661694717427666796369991723220010724434776081114941401053743067711522610433603719985317676522104916077791502348728500205268379534229312506248585900422685375951849126613119673352061771188967170447557606288867336925979358703485446618703755555472520176638348779108848986300808025855352878644221909984404629439439637902952670795098166449788649373687101126696018666632603518924911150569618681829482413621562156058024269634889436758923427492187903514950077090141848747141942443518474532502656157760500095106517948755956378580657901901486793641602621933816377973006790794830521174718853473141421584522050547876069480467608861190635619492694769501959234953976422868997588680535273945659728689872182032099747636756048560932551507160980302288933815243748852381527734833818313869070932010204540379806409152496233610797754522803292092720368275805905080756770429670967067067619951300995161449",
            "unit_density_upper": "13385260787596681910194535309541934732665758952557592106544984859925357463674545224338786544857856205185975463268225091060716131883455524657134731045135704430982692828520296545974494708027719051761875119887295090622209334974208623254820425419279232286722673499126286996603826500930908393357467940288863679283661184527086396502605712031003131086622220220582281142094312196692279452576410802469139256897283691183900925366186561548711266904900681497557092625564590380909294642971540268374624227257086296679065865784174417720449846095108478846621230109686737781062573148181686894355823549886747348660702896363421641050462432865759631951622955121202510685228734505945988582612958394551045864751311714634593221265587794627928644235239691766101357629796668133636785301096715735610899202001867642908160702303668096445713479303892910112145855216673360724337681112073840828159139219079835861789251503949021133569043253909986755486608130044228655397600885535877512305624468626452031671399895621179513672012057083610164081307967956310826395027201227913314812961144520326178531863707408150026457946349996468185557510533471893826937273002395120012329252746449982464424290339203460798602558885332255978805536399732269034090210008141152198667533000059836593528780059764169592741901981247566213620991465246670210469519570323290238455157012008951343310277884629528680555093131622517378275339796646129816959738103457049680910546384638786106352403070011518210234893367086987419507631034987334395754462599011790804028136635761628468043009431421858156144959153349405848987934617999795347104312664825523445748110053656042785851860685624199291918629585142576734180145620934236158729581123604312710237019621394130766341732897336193537787171014757503720944419525346900125267233755720344586508749101982680117071940405867139977933932594818532691049473088213491837019545400470349102195589543206441236019387335970524032122676056072915525173778443207375/17776266165135738996823628054379814470294429433962844021786082537013674694677871511558639886195341191844884462617370058157380217711388174503815325158254981471185287759656492152322672654208908744677383623737899441278526429620650811565266119622531152866911008499344337268861486723716304786431598040256004687990316679055599769906811607274129457037948888363225711290976681223641933814027297486306320518487411480515750426887986402288086401521728013118311143544283770483147133772112470834691533833021959210662757789969127576191461688566593892194835309979890910741492098756393764062498548055990646428503902624733216870561704241134817812586553654259883812065396722123199432789249599854993302003529805999134528953054423741217129586608732297634262828045609011492658278521233716128219761670976183370643985557993780612961083698404218140259935880636459644153946387878562390531550491128602081902631266985944336021993405488305989304862252588697727489812655813938101825116484855584307944589031933109919741904115589628716234668615129184748633907693077329783807838108454657992916971864137652441129811618444530913327815480007149623184054076627600702495378474348406955735813323545117681403277385194334899152333470178919689486208337499057266948456917301232751075413115568041180792644780298371737525911557950652905802323631079135837036981680117758899186072565990867205350570235252429481273322936419626293091935301780530065444299859099582458067417797345777755069012616607433713079121219654942414374770705349513089926291172615618328125269009966718060094565831427961629012316355001770771840333396737678632503970919053771934600991195761068414622544251982004527196553680783145902315427614389681367031917379653645072574127090412995129846334639489969317615245998392453690182630439819126581454688066498424504032373955034338107320201525955876829165901587685156555878875912713954673469693586537606101664155740531836348535528061813578850537270053837846953113978044711746634200663440966",
            "endpoint_mass_lower": "317/4925",
            "unit_tv_lower": "5635076374348029261993090093172478777704420472158513468506694135674956015371539128039354793488790772306231239419837784702464587203969122161113449501692802176839717760874719461888993887061634309882268148235989736448256361859819072300744431599027994484062812224762164319039141072405959450315619615302879640575845663423339597454536625885427006547233897108367217347486917527292878584460285568534289116791799963019554062121331178685104267103307068101076163687910552253651005549384184573416310617441982793663459383598468417333452205264465864436775734256352203213034586047457213649521832550177301745080942324085727316984868013747583284825347656818209640942866894725692477140220200788908125217677164507956276858025088425081929868760392766735328296601915508070314118809283038826318915859141288960886242096886144775738804334252814459003554108786762568311229332375201959461559389386199496883657147968465670758317941348173686545984385141534352076245105208247606733521457873092392434073458926047739357675619365656321401904016686846730657567601925455441025342495549306588245714033458560370004513520440487030096158522023386125163571409685135551951657627291347338898716027597741583435062664942966873401369133002284423964617781626505536355892161359497887806615862460490616711243100659360711553919625335112717272078946788483976957756852746543008658101161214680512447846620489654342445061570416269801076470249766340024697344573145219112497211915788933063915932653442982701460961619903431338506969410182754574423786989097251919287410143089739786477046242542458724575454531884142320749555440942037860925765132347961214528639943353288377993332271867575114707430817626744551783283726571113156131934708237123744818964536420821538839652714624296040649513600737234217970646168716837475054973783596883626652015621048796624431176619028436375539091907631803303595574183056820212834933415485123812966440053279263809207262103871817100137684952235739279957554881064662202182777514464347/87548110863293514559356368167820586266200064962267006807296456494792347871288517194426301439512055369836055978390547536425097572228586759431290476404405783745587542216308223850189162821978875567536114346909154748296742665881705246958935639140965927869536716859270861049142822114302801073175620348260823088352309644348828866791047165825087575911898275188886628108060155026436524034084440120058628553550501541540070852423333031268825527494510464607682381955597569629499633827653918860855804127633149112514082115597953312742948816190474919059563901650962735401848586375239288007805349175753933660381720426811093087516393387588977726988776747229927774422078856456757206487054279285842012367384294545737555093793036925494363214048006565848744428124624381601342021717076051931482326229557703100421628873119369518833337214640774340780184212134563747458185960301919773367886168808365253370458989905775854908317522029906997326446593999336307887327329883645151488698687913752716627100982270566354728877769278921427455742929511234887021995388405849185253602684139190615116086430877938272564322220839314748139491239035211894181466327390933459789738986165904256998880618459704580911141122082099378325242340631179470719576062182857039721150317708571299046409594172602815403775542969480807315114422906965561076443883064743997407134774579962578491407387505020986351558408618215195271115461866659493477781361269110572313176806065443605982032651927955443714887136791611036914672006800591390795745723846351967886984025131920266016949874086086445965736719782711022885658048383721051313641978933067265082056776339826777909881639123261942016030441011372296443026877856993568903481000869180732632193094794201982427575920284001014493198099488098889255086542082834424149454916109198413664338727504740682359441728544115178551992515332693383642065319349396037703463870116226766838240913697710050695967022119294016537475704431875838896055015151396244086341870205352173438267446757550"
          },
          {
            "R": 1,
            "beta": "41/25",
            "threshold": 1,
            "word_count": 1,
            "haar_density_upper": "1/3",
            "unit_density_upper": "1/2",
            "endpoint_mass_lower": "83/200",
            "unit_tv_lower": "0"
          },
          {
            "R": 2,
            "beta": "41/25",
            "threshold": 3,
            "word_count": 3,
            "haar_density_upper": "1/3",
            "unit_density_upper": "1/2",
            "endpoint_mass_lower": "83/200",
            "unit_tv_lower": "0"
          },
          {
            "R": 4,
            "beta": "41/25",
            "threshold": 6,
            "word_count": 15,
            "haar_density_upper": "5/27",
            "unit_density_upper": "5/18",
            "endpoint_mass_lower": "11/50",
            "unit_tv_lower": "0"
          },
          {
            "R": 8,
            "beta": "41/25",
            "threshold": 13,
            "word_count": 1287,
            "haar_density_upper": "143/729",
            "unit_density_upper": "143/486",
            "endpoint_mass_lower": "11/50",
            "unit_tv_lower": "0"
          },
          {
            "R": 16,
            "beta": "41/25",
            "threshold": 26,
            "word_count": 5311735,
            "haar_density_upper": "5311735/43046721",
            "unit_density_upper": "5311735/28697814",
            "endpoint_mass_lower": "41/275",
            "unit_tv_lower": "0"
          },
          {
            "R": 32,
            "beta": "41/25",
            "threshold": 52,
            "word_count": 125994627894135,
            "haar_density_upper": "41998209298045/617673396283947",
            "unit_density_upper": "41998209298045/411782264189298",
            "endpoint_mass_lower": "19/175",
            "unit_tv_lower": "474176392438787/72061896233127150"
          },
          {
            "R": 64,
            "beta": "41/25",
            "threshold": 104,
            "word_count": 99479546957870140573576159095,
            "haar_density_upper": "33159848985956713524525386365/1144561273430837494885949696427",
            "unit_density_upper": "33159848985956713524525386365/763040848953891663257299797618",
            "endpoint_mass_lower": "89/1025",
            "unit_tv_lower": "33921790346290726667261160963877/782116870177738954838732292558450"
          },
          {
            "R": 128,
            "beta": "41/25",
            "threshold": 209,
            "word_count": 225418982581060883944894578911094452923332193693963685765879,
            "haar_density_upper": "225418982581060883944894578911094452923332193693963685765879/11790184577738583171520872861412518665678211592275841109096961",
            "unit_density_upper": "225418982581060883944894578911094452923332193693963685765879/7860123051825722114347248574275012443785474394850560739397974",
            "endpoint_mass_lower": "89/1025",
            "unit_tv_lower": "468496494466901862133388179726604293250491722605387127896393711/8056626128121365167205929788631887754880111254721824757882923350"
          },
          {
            "R": 256,
            "beta": "41/25",
            "threshold": 419,
            "word_count": 1633771249844278878291920849770015727051165693372800735095076918812476804994144796064964419016022259480014382691939833591,
            "haar_density_upper": "1633771249844278878291920849770015727051165693372800735095076918812476804994144796064964419016022259480014382691939833591/139008452377144732764939786789661303114218850808529137991604824430036072629766435941001769154109609521811665540548899435521",
            "unit_density_upper": "1633771249844278878291920849770015727051165693372800735095076918812476804994144796064964419016022259480014382691939833591/92672301584763155176626524526440868742812567205686091994403216286690715086510957294001179436073073014541110360365932957014",
            "endpoint_mass_lower": "89/1025",
            "unit_tv_lower": "6573219309953534960470541811838971197882873645598941434029432407732684917580476783199516440319080682327144079813329703743471/94989109124382234056042187639601890461382881385828244294263296693857982963673731226351208921974899839904638119375081280939350"
          },
          {
            "R": 512,
            "beta": "41/25",
            "threshold": 839,
            "word_count": 121253409392014929922573116826672651202063910974680100665877846294922560294484729689719513247865925633847147293083609035799615646937424245332530364997795868242182642194118309235596881921010911044771200262985206744148807200130127721028674221815,
            "haar_density_upper": "4490867014519071478613819141728616711187552258321485209847327640552687418314249247767389379550589838290635084929022556881467246182867564641945569073992439564525283044226604045762847478555959668324859268999452101635141007412226952630691637845/715679623418107966868669211926651150200054287466789946303131023292683953570945814815479238140223309421854901084984671092783463300049368180892520017730690353428168523471385166028817123052124901411890496284008973207103389061443921592417497649683",
            "unit_density_upper": "4490867014519071478613819141728616711187552258321485209847327640552687418314249247767389379550589838290635084929022556881467246182867564641945569073992439564525283044226604045762847478555959668324859268999452101635141007412226952630691637845/477119748945405311245779474617767433466702858311193297535420682195122635713963876543652825426815539614569934056656447395188975533366245453928346678487126902285445682314256777352544748701416600941260330856005982138068926040962614394944998433122",
            "endpoint_mass_lower": "89/1025",
            "unit_tv_lower": "37860518966259024435295208620709469449569313324916681140558929883799409974770679533423527348947228441448823168990175697368314895132156591641628646084512043749766250605636584037469563968906218823739188695460094006112114885048140054703645931756733/489047742669040444026923961483211619303370429768973129973806199250000701606812973457244146062485928104934182408072858580068699921700401590276555345449305074842581824372113196786358367418952015964791839127406131691520649191986679754818623393950050"
          },
          {
            "R": 1024,
            "beta": "41/25",
            "threshold": 1679,
            "word_count": 944077106016489477927720171950868405778561310221003275440098575002865646756590201803151904255556347747703809065679059685902689066331952227088886750279910749725407719550164446641512300273071758463762560769086443406796436023687464744858914911525468852281654974279718376583890584786703869125729886551088560396024210639254595091724851311398956402112522701098124484418688605150270597090835962477076829971080893538074426908336728168638985395571869856274328205295140189153590993413357043087095,
            "haar_density_upper": "34965818741351462145471117479661792806613381860037158349633280555661690620614451918635255713168753620285326261691817025403803298753035267669958768528885583323163248872228312838574529639743398461620835584040238644696164297173609805365144996723165513047468702751100680614218169806914958115767773575966242977630526319972392410804624122644405792670834174114745351274766244635195207299660591202854697406336329390299052848456915858097740199835995179862012155751671858857540407163457668262485/13829327731148890501220731636476540304644806547545703990764330804521445948787601897407173664400147304461806113534499079929952853873783735503013012480844784715340435133120836331066926664887274232798956223742469677362866775019172889345948788829502767837746384693446156856516107261429281047579807168166886526013946215090471503042389891073657638942696955311605634885953504556574767747608624532434706073536493313941367639400739736555811370885157649048044389914768491636899141150396382730013203",
            "unit_density_upper": "34965818741351462145471117479661792806613381860037158349633280555661690620614451918635255713168753620285326261691817025403803298753035267669958768528885583323163248872228312838574529639743398461620835584040238644696164297173609805365144996723165513047468702751100680614218169806914958115767773575966242977630526319972392410804624122644405792670834174114745351274766244635195207299660591202854697406336329390299052848456915858097740199835995179862012155751671858857540407163457668262485/9219551820765927000813821090984360203096537698363802660509553869680963965858401264938115776266764869641204075689666053286635235915855823668675341653896523143560290088747224220711284443258182821865970815828313118241911183346115259563965859219668511891830923128964104571010738174286187365053204778777924350675964143393647668694926594049105092628464636874403756590635669704383178498405749688289804049024328875960911759600493157703874247256771766032029593276512327757932760766930921820008802",
            "endpoint_mass_lower": "89/1025",
            "unit_tv_lower": "784700147838282254373322181680954720448813138747840349476976181832052560075267899362891166981744100937274703318146166291471637615289307157150397669454682836870623487804468934983765422569241287722910046135078622912716526913201308050693687848909252907499296738157927109190382073459382843421073257395869868158089519284062940292773727144659837306445747653354320351509939202939027798875959616274866495521670532335464617434775552281094624301020792117492071341964133515127036790914307932011736253/9450040616285075175834166618258969208173951140822897727022292716422988065004861296561568670673433991382234177581907704618801116813752219260392225195243936222149297340965904826229066554339637392412620086224020946197958962929768141053065005700160224689126696207188207185286006628643342049179534898247372459442863246978488860412299758900332719944176252796263850505401561446992757960865893430497049150249937097859934553590505486646471103438191060182830333108425135951881079786104194865509022050"
          },
          {
            "R": 2048,
            "beta": "41/25",
            "threshold": 3358,
            "word_count": 31581933227092794699189121584825511097235308046843773561279931831051548372401968313969828990488288601670187391569635039647217482208792361015164860936782077084874678422842106379576282977844183428550166751483096569851608841109621139714786505598632053873506098845749684947983567201565233867951662508599211982189991441015097341994480316196940270222024713369569481599607379523219112564876110982419826679228309886301788278169447238606663863568699729255756786170741276170303839447073612951077525431301905501489134164640069774901172306541776637326819290367274674973062784223680416122489053859816070789597397510711767282774935269992397075022111823898585187491572739863238985698218418655631168793399663753771058722264119099820184467858020662671571740710557332163249237674272114643850444352096273084263947026332006075687966939587725581993116551891226106830298573834862454209421100191524611119265944488191528316217857962359416598927744998215283129727848696517126846304083321709340733175,
            "haar_density_upper": "129966803403674052260037537386113214391914847929398245108147867617496083837045137094526045228346866673539865808928539257807479350653466506235246341303629946851336125196881096212248078098124211640124143010218504402681517864648646665492948582710419974788090941752056316658368589306852814271406018553906222148930005930103281242775639161304280947415739561191643957200030368408309105205251485524361426663490987186427112255841346660932773101105760202698587597410457926626764771387134209675216154038279446508185737303045554629222931302641056120686499137313887551329476478286750683631642196953975599957190936258073116390020309753055131995975768822627922582269846666103864138675795961545807278985183801455847978280922300822305285875958932768195768480290359391618309620058732982073458618732906473597794020684493852163324966829579117621370850007782823484898348040472684996746588889677056012836485368264162667967974724124935870777480432091420918229332710685255666034173182393865599725/573750916486571158307552625378665461862577086888881426994906519683963984639503405034917705662626726535091389539607325131507280338373503603355386821733487034706935808990654760055124507331239379185255481955999785069143846520853634615080496457370142689857465658504911066673306971353846448214726846512668116010848772740904288483065232404572361049806082276260132497788870224915513649050217986087458201755744914125454931308377972267080006402036804519308459558841960401069042768051751127051420108395038584304430221031152639663511346619014525080483363619793101398302549660993559670596063300825059263065827003720260326437452872287727502569033592100882891915753712876244789470670143252080125100707166044816376284981042804783854584444332563685844557407358756246924532662131623597466383045063371632744107248193201993971133229058449705500371807536753380944042754855016140660435551311789993924161569086576396339269898287791178619640940768066466285501235599693117270969578859347105662957627",
            "unit_density_upper": "129966803403674052260037537386113214391914847929398245108147867617496083837045137094526045228346866673539865808928539257807479350653466506235246341303629946851336125196881096212248078098124211640124143010218504402681517864648646665492948582710419974788090941752056316658368589306852814271406018553906222148930005930103281242775639161304280947415739561191643957200030368408309105205251485524361426663490987186427112255841346660932773101105760202698587597410457926626764771387134209675216154038279446508185737303045554629222931302641056120686499137313887551329476478286750683631642196953975599957190936258073116390020309753055131995975768822627922582269846666103864138675795961545807278985183801455847978280922300822305285875958932768195768480290359391618309620058732982073458618732906473597794020684493852163324966829579117621370850007782823484898348040472684996746588889677056012836485368264162667967974724124935870777480432091420918229332710685255666034173182393865599725/382500610991047438871701750252443641241718057925920951329937679789309323093002270023278470441751151023394259693071550087671520225582335735570257881155658023137957205993769840036749671554159586123503654637333190046095897680569089743386997638246761793238310439003274044448871314235897632143151231008445410673899181827269525655376821603048240699870721517506754998525913483277009099366811990724972134503829942750303287538918648178053337601357869679538973039227973600712695178701167418034280072263359056202953480687435093109007564412676350053655575746528734265535033107329039780397375533883372842043884669146840217624968581525151668379355728067255261277169141917496526313780095501386750067138110696544250856654028536522569722962888375790563038271572504164616355108087749064977588696708914421829404832128801329314088819372299803666914538357835587296028503236677427106957034207859995949441046057717597559513265525194119079760627178710977523667490399795411513979719239564737108638418",
            "endpoint_mass_lower": "941/10925",
            "unit_tv_lower": "358513187615390500957330436891606179541225022794662939373664841228018928314595417969147343641568143594605575337217784341107353820367088805590992599888732042603466883672361493498462630679242163530048582751343894672776944134744226983706654314324091509212690229563439660566895229857802304850790197626245705967162069784674245294132265270631145229227831993267837743380474255988804785529802710792845129981805337093023677372727381223277500136748174938231691560411813905422248758030394099129555811516952668933877296146840649931251857587847091862371396774408384722370191623471343682135254686382531660933763162688557195988534463331115592627917704836899990807604864469537046545552036795925043868654049032417234916948721776731254424059883110278427280242902554242550560124111430212314758428193431467717414047357223955549673253766720963390553104058388260298990307093371294824057112705976534351483785737663973326354432735346601129666506201446431076239453006343245816503492462412764637551755713/4178819175077193269673341621507946780565769782840686393279569151698204354791049800004317289576131324930582287146806684707811358464487017911105067351625563902782182475481935502401490161729193478399277426912865101253597682160217305446502949197845872591128541546110768935603919108027181631163927198767266111612348561462919567784991776013302029646087632578761298358895604804801324410582420998670320569454342124547063416362686231345232713294834726248963280453565611587786194827310254042024509789477197689017266776510228392215907641208489124336187165030826421850970236697569759600841327707675848299329440010429229377552781753162281977044461329134763729453072875448649549978047543352650244483483859359745940608945261761509074223369555505511901193116929607998433679555858658534880156511544890058486247791007154522756420351642375355061041331559353791209111397860700891143505598720870455747643428180564753337682425862745750946384851927417429446067332617764870790228432692244752911874716650"
          },
          {
            "R": 4096,
            "beta": "41/25",
            "threshold": 6717,
            "word_count": 128077471413359847859700177782781915376603050536947698029051332702884598911717756797463773210892876646045905316672140255625109012764337088373445873078513377541464028542751353122970733839859620182690215895319068402137891553623064153536582944838361886743363561988622089684210202771268326458123251122160774440054989796793103603699825141200335681597153901954026599720402601127259225231282838688294673009714534296358725790131450268033975211096191685445078285384714084592679358350090203409321847506391908681919873644817255725173332371654488349432270177505902674898880058084520508860349415305407944253340317693054994098710557927147753717882381166242577426366633299167636323601168141830493107930714920574572507021482859830501983419471596206683182002897447836546252490404322076126720492898505144384056299525501671203342107106086288412734356301587985136698460223139503573643988098364717400009136905300373695658003916860574061912298480491337882037041638238126578143402666987684522965538444591592708981001578153938109468066676710945984344807650708139727684026005908954425317023083291184724000506450140033331224697788450770832371107949918757158442848610878184428099356436955626237375734000218426581274634904213910796542816246249906368587927621177242194629707335266709887410789401434020693711407672143526103614352371126667011021014634262000168385738849990237598625422406186232638754795568888784821446626501781462676175903539650455154734947225649692711393494435958561732691603341155247192590452904462054892001125578177322333400619831839472947731158736397398383549530316477312743335623158279131379341625115487385286447885655695838205256672335089641079466154717159438285870888960956722235237811933247320522967295013114520425488255666087673846178761227811969076821271576684721512640961018872463364031223902371874445325291950939578246101480228920532714979440259469453593201144675604943337291580623051948471438083305526944817861586562105198772258312529607540244406640375,
            "haar_density_upper": "527067783594073447982305258365357676446926133896904107115437583139442793875381715215900301279394554098954342866963540146605386883803856330754921288388943940499851969311733963469015365596130124208601711503370651860649759479930305158586761089869802003059109308595152632445309476424972536864704737128233639671008188464169150632509568482305908154720797950428093002964619757725346605890052834108208530904175038256620270741281688345818828029202434919527071133270428331657116701029177791807908837474863821736295776316120393930754454204339458228116338179036636522217613407755228431524071667923489482524034229189526724686051678712542196369886342247911841260768038268179573348152955316174868756916522306891244884862069382018526680738566239533675646102458633072206800372034247226858932069541173433679244030969142679849144473687597894702610519759621338011104774580821002360674848141418590123494390556791661299004131345105243053137030783914970707971364766412043531454331962912281987512503887208200448481487975942132137728669451485374421172047945300986533679119365880470886078284293379361004117310494403429346603694602678069269016905143698589129394438727893763078598174637677474227883679013244553832405904955612801631863441342592207278139619840235564586953528128669588014036170376271690097577809350384881084832725807105625559757261869390947195003040534939249377059351465786965591583520859624628894842084369471039819653924031483354546234350722838241610672816608882970093381083708457807376915444051284176510292697852581573388479917003454621184078842536614808162755268792087706762698037688391487157784465495832861261102410105744190145089186564154901561589114062384519694941929880480338416616510013363458942252242852323129322996936897480139284686260196757074390210994142735479475888728472726186683256065441859565618622600621150527761734486538767624341479178022508039478194011010719931429183459354123244738428326360193188550870726593025509350857253208261482487270125/79993197743110825485706326244709165116324932452832798098037371416561536126050421802013879487879035363301980081778165261708210979701246785267168963212147416620333794918454214685452026943940089351048226306820547485753368933292928652043697538301390187901099538247049517709876690256723371538942191181152021095956425055750198964580652232733582556670769997634515700809395065506388702163122838688378442333193351662320876920995938810296388806847776059032400145949276967174162101974506118756111902248598816447982410054861074092861577598549672514876758894909509098336714444403771938281243466251957908928267561811299475917527669085106680156639491444169477154294285249554397447551623199347469859015884126996105380288744906835477083139739295339354182726205240551716962253345551722576988927519392825167897935010972012758324876642818981631169711462864068398692758745453530757391977210078709368561840701436749512098970324697376951871880136649139773704156951162721458213024181850129385750650643698994638838568520153329223056008768081331368852584618847984027135271488045960968126373388619435985084152283000389109975169660032173304328243344824203161229203134567831300811159955953029566314748233374507046185500615805138602687937518745757701268056127855547379839359020056185313566901511342672818866602010777938076110456339856111266666417560529915046337326546958902424077566058635932665729953213888318318913708858012385294499349365948121061303380088055999897810556774733451708856045488447240864686468174072808904668310276770282476563710544850231270425546241425827330555423597507968473281500285319553846267869135741973705704460380924807865801449133919020372384491563524156560419424264753566151643628208441402826583571906858478084308505877704861929268606992766041605821836979186069616546096299242910268145682797654521482940906866801445731246557144583204501454941607212796030613621139419227457488700832393263568409876278161104827417715242270311289012901201202859853902985484347",
            "unit_density_upper": "527067783594073447982305258365357676446926133896904107115437583139442793875381715215900301279394554098954342866963540146605386883803856330754921288388943940499851969311733963469015365596130124208601711503370651860649759479930305158586761089869802003059109308595152632445309476424972536864704737128233639671008188464169150632509568482305908154720797950428093002964619757725346605890052834108208530904175038256620270741281688345818828029202434919527071133270428331657116701029177791807908837474863821736295776316120393930754454204339458228116338179036636522217613407755228431524071667923489482524034229189526724686051678712542196369886342247911841260768038268179573348152955316174868756916522306891244884862069382018526680738566239533675646102458633072206800372034247226858932069541173433679244030969142679849144473687597894702610519759621338011104774580821002360674848141418590123494390556791661299004131345105243053137030783914970707971364766412043531454331962912281987512503887208200448481487975942132137728669451485374421172047945300986533679119365880470886078284293379361004117310494403429346603694602678069269016905143698589129394438727893763078598174637677474227883679013244553832405904955612801631863441342592207278139619840235564586953528128669588014036170376271690097577809350384881084832725807105625559757261869390947195003040534939249377059351465786965591583520859624628894842084369471039819653924031483354546234350722838241610672816608882970093381083708457807376915444051284176510292697852581573388479917003454621184078842536614808162755268792087706762698037688391487157784465495832861261102410105744190145089186564154901561589114062384519694941929880480338416616510013363458942252242852323129322996936897480139284686260196757074390210994142735479475888728472726186683256065441859565618622600621150527761734486538767624341479178022508039478194011010719931429183459354123244738428326360193188550870726593025509350857253208261482487270125/53328798495407216990470884163139443410883288301888532065358247611041024084033614534675919658586023575534653387852110174472140653134164523511445975474764944413555863278969476456968017962626726234032150871213698323835579288861952434695798358867593458600733025498033011806584460171148914359294794120768014063970950037166799309720434821822388371113846665089677133872930043670925801442081892458918961555462234441547251280663959206864259204565184039354933430632851311449441401316337412504074601499065877631988273369907382728574385065699781676584505929939672732224476296269181292187495644167971939285511707874199650611685112723404453437759660962779651436196190166369598298367748799564979906010589417997403586859163271223651388759826196892902788484136827034477974835563701148384659285012928550111931956673981341838883251095212654420779807641909378932461839163635687171594651473385806245707893800957833008065980216464917967914586757766093182469437967441814305475349454566752923833767095799329759225712346768886148704005845387554245901723079231989351423514325363973978750915592412957323389434855333592739983446440021448869552162229882802107486135423045220867207439970635353044209832155583004697457000410536759068458625012497171800845370751903698253226239346704123542377934340895115212577734673851958717406970893237407511110945040353276697558217697972601616051710705757288443819968809258878879275805905341590196332899577298747374202253392037333265207037849822301139237363658964827243124312116048539269778873517846854984375807029900154180283697494283884887036949065005312315521000190213035897511912757161315803802973587283205243867632755946013581589661042349437706946282843169044101095752138960935217722381271238985389539003918469907952845737995177361070547891319457379744364064199495273512097121865103014321960604577867630487497704763055469667636627738141864020409080759612818304992467221595509045606584185440736551611810161513540859341934134135239902601990322898",
            "endpoint_mass_lower": "941/10925",
            "unit_tv_lower": "50176641168642425935613895312566574717025991624064284996131874846393805250552542731891306687937970799074577761773014097502182690747543259493857165406678163480606106462745546652456005909962611664617274996113915798357702512196779002464888695329498616956406356224452662067486512015021185587131154368389575281683258220514987102476269000299198265171539387131777756058369782623488029745329711976630110645489834497203009878646937111214089840799619144431496524973382104644401004638714761398958698606571577964448496209726593532284802854411312149084877909078626065769226967362819870077819000679089530745069942035667975646128495958133656161436499957686593564594841055735712136925223049353816881114795329329353988384105520113457404419009382440054618557139084878877460460971378306479010953364306028335565025489178104786611787377220070802954172971108351712328819333318886159019776663740098679114028890484487911690395763558542533027270616996579413648756540202674209876722698170619684646861263042201553841495658053384698136864814795931067677970112933499566411646535788427269860181167204687671790488217251759410858811454696649128341820648631021876058214798842450596680567327309950588195512429210387723556418351803450213561738028663170844730980202194625482742778757953774538128582869620942646821332290527540198254107813006957838996158934886510276304177445574373909405215400702844703035502599547213626327857207154699903639228783118077323475902831625483594770226016161333325574089014746387534234384899975415173233545032569851086608365272042782341910523280766423161922590968858445330708878702928721102561511109203256197369320601803090879202107323981985387976310679779689331358784914838126251433901227390344044087816670482723621368348945744578413106154256069247196347852676498384954333310327366487841293877102546984161210545455861654219219543232769760920950136041571598142873645725225369909747047826227930215467028389034247984481795099296213144951101904729960491652299467731393/582617123562323845620894409482298419263899924698132212814038855150623188118067238791334422270052307562716088262284303656108136635490747419362547282061807017718097806322741530292375596241696984106801248268009654187903703730816830349051597070628458535213008303566010653986935227369801889375295625769390553648882629156047282458695750428409592954418774816104722687561760727104864380754744675113689654993424911273903720241253754334992031809874635629952647729663900577585147309380986231607015021377294713129471886566238156309675156842770114816685727284590924599552403536740805617148389912535093436694215408525631182932659856503193653807524296018367691940443377567587861409667655635247405473165689391621634186436358738118391422201101201054962964189194835351671875078533435046102402688766244409972856626663246159589799518215198249547019398487859964837145592862719882349671567346739933234358739775464325613120833864879228799466860328594568018478609794301821287318192791141775692883905521607677619540907388450081174591263860859030136476324640609483664301894004601415717853752847111558758029575794519500684319152357234328899857372361469613024286029496769037974241281679191232007992416299744326319717729485114092822910478261531601924235675464547903416496664862742549700478932674279133697411751311832648987671157008618677058887074565859547920823528350350672655364939460398376248733159241153251756088179515856872894936927881988815063159618308007865922386888509308639946168197974190737631133109867830291522334193182476890704305691801659184419599395125051442390878668535183037047066927078077417180317646871987375156547486441069017289253887858710198378867046887667606948388140061621806804471092118148217253617015388285915380713617809283744384839687597312669695735712665071873707177401379485863119661056376250431467419605013203863075912424536381006118930158039199864422969207298770039982042704395930936323251932225940046826359026014535433888310630415427495935926744277660650"
          }
        ],
        "support_counts": [
          {
            "R": 1,
            "words": 1,
            "distinct_residues": 1,
            "modulus": 3,
            "density": "1/3"
          },
          {
            "R": 2,
            "words": 3,
            "distinct_residues": 3,
            "modulus": 9,
            "density": "1/3"
          },
          {
            "R": 3,
            "words": 4,
            "distinct_residues": 4,
            "modulus": 27,
            "density": "4/27"
          },
          {
            "R": 4,
            "words": 15,
            "distinct_residues": 11,
            "modulus": 81,
            "density": "11/81"
          },
          {
            "R": 5,
            "words": 56,
            "distinct_residues": 36,
            "modulus": 243,
            "density": "4/27"
          },
          {
            "R": 6,
            "words": 84,
            "distinct_residues": 57,
            "modulus": 729,
            "density": "19/243"
          },
          {
            "R": 7,
            "words": 330,
            "distinct_residues": 206,
            "modulus": 2187,
            "density": "206/2187"
          },
          {
            "R": 8,
            "words": 1287,
            "distinct_residues": 734,
            "modulus": 6561,
            "density": "734/6561"
          },
          {
            "R": 9,
            "words": 2002,
            "distinct_residues": 1215,
            "modulus": 19683,
            "density": "5/81"
          },
          {
            "R": 10,
            "words": 8008,
            "distinct_residues": 4458,
            "modulus": 59049,
            "density": "1486/19683"
          },
          {
            "R": 11,
            "words": 31824,
            "distinct_residues": 16132,
            "modulus": 177147,
            "density": "16132/177147"
          },
          {
            "R": 12,
            "words": 50388,
            "distinct_residues": 27469,
            "modulus": 531441,
            "density": "27469/531441"
          }
        ],
        "lifts": [
          {
            "word": [
              1
            ],
            "modulus": 6,
            "repetitions": 1,
            "negative_fixed_point": "-1",
            "positive_lift_bits": 4,
            "operations": 1
          },
          {
            "word": [
              1
            ],
            "modulus": 6,
            "repetitions": 8,
            "negative_fixed_point": "-1",
            "positive_lift_bits": 11,
            "operations": 8
          },
          {
            "word": [
              1
            ],
            "modulus": 6,
            "repetitions": 64,
            "negative_fixed_point": "-1",
            "positive_lift_bits": 67,
            "operations": 64
          },
          {
            "word": [
              1
            ],
            "modulus": 62208,
            "repetitions": 1,
            "negative_fixed_point": "-1",
            "positive_lift_bits": 17,
            "operations": 1
          },
          {
            "word": [
              1
            ],
            "modulus": 62208,
            "repetitions": 8,
            "negative_fixed_point": "-1",
            "positive_lift_bits": 24,
            "operations": 8
          },
          {
            "word": [
              1
            ],
            "modulus": 62208,
            "repetitions": 64,
            "negative_fixed_point": "-1",
            "positive_lift_bits": 80,
            "operations": 64
          },
          {
            "word": [
              1
            ],
            "modulus": 3869835264,
            "repetitions": 1,
            "negative_fixed_point": "-1",
            "positive_lift_bits": 33,
            "operations": 1
          },
          {
            "word": [
              1
            ],
            "modulus": 3869835264,
            "repetitions": 8,
            "negative_fixed_point": "-1",
            "positive_lift_bits": 40,
            "operations": 8
          },
          {
            "word": [
              1
            ],
            "modulus": 3869835264,
            "repetitions": 64,
            "negative_fixed_point": "-1",
            "positive_lift_bits": 96,
            "operations": 64
          },
          {
            "word": [
              1
            ],
            "modulus": 14975624970497949696,
            "repetitions": 1,
            "negative_fixed_point": "-1",
            "positive_lift_bits": 65,
            "operations": 1
          },
          {
            "word": [
              1
            ],
            "modulus": 14975624970497949696,
            "repetitions": 8,
            "negative_fixed_point": "-1",
            "positive_lift_bits": 72,
            "operations": 8
          },
          {
            "word": [
              1
            ],
            "modulus": 14975624970497949696,
            "repetitions": 64,
            "negative_fixed_point": "-1",
            "positive_lift_bits": 128,
            "operations": 64
          },
          {
            "word": [
              1,
              2
            ],
            "modulus": 6,
            "repetitions": 1,
            "negative_fixed_point": "-5",
            "positive_lift_bits": 6,
            "operations": 2
          },
          {
            "word": [
              1,
              2
            ],
            "modulus": 6,
            "repetitions": 8,
            "negative_fixed_point": "-5",
            "positive_lift_bits": 27,
            "operations": 16
          },
          {
            "word": [
              1,
              2
            ],
            "modulus": 6,
            "repetitions": 64,
            "negative_fixed_point": "-5",
            "positive_lift_bits": 195,
            "operations": 128
          },
          {
            "word": [
              1,
              2
            ],
            "modulus": 62208,
            "repetitions": 1,
            "negative_fixed_point": "-5",
            "positive_lift_bits": 19,
            "operations": 2
          },
          {
            "word": [
              1,
              2
            ],
            "modulus": 62208,
            "repetitions": 8,
            "negative_fixed_point": "-5",
            "positive_lift_bits": 40,
            "operations": 16
          },
          {
            "word": [
              1,
              2
            ],
            "modulus": 62208,
            "repetitions": 64,
            "negative_fixed_point": "-5",
            "positive_lift_bits": 208,
            "operations": 128
          },
          {
            "word": [
              1,
              2
            ],
            "modulus": 3869835264,
            "repetitions": 1,
            "negative_fixed_point": "-5",
            "positive_lift_bits": 35,
            "operations": 2
          },
          {
            "word": [
              1,
              2
            ],
            "modulus": 3869835264,
            "repetitions": 8,
            "negative_fixed_point": "-5",
            "positive_lift_bits": 56,
            "operations": 16
          },
          {
            "word": [
              1,
              2
            ],
            "modulus": 3869835264,
            "repetitions": 64,
            "negative_fixed_point": "-5",
            "positive_lift_bits": 224,
            "operations": 128
          },
          {
            "word": [
              1,
              2
            ],
            "modulus": 14975624970497949696,
            "repetitions": 1,
            "negative_fixed_point": "-5",
            "positive_lift_bits": 67,
            "operations": 2
          },
          {
            "word": [
              1,
              2
            ],
            "modulus": 14975624970497949696,
            "repetitions": 8,
            "negative_fixed_point": "-5",
            "positive_lift_bits": 88,
            "operations": 16
          },
          {
            "word": [
              1,
              2
            ],
            "modulus": 14975624970497949696,
            "repetitions": 64,
            "negative_fixed_point": "-5",
            "positive_lift_bits": 256,
            "operations": 128
          },
          {
            "word": [
              1,
              1,
              2
            ],
            "modulus": 6,
            "repetitions": 1,
            "negative_fixed_point": "-19/11",
            "positive_lift_bits": 3,
            "operations": 3
          },
          {
            "word": [
              1,
              1,
              2
            ],
            "modulus": 6,
            "repetitions": 8,
            "negative_fixed_point": "-19/11",
            "positive_lift_bits": 34,
            "operations": 24
          },
          {
            "word": [
              1,
              1,
              2
            ],
            "modulus": 6,
            "repetitions": 64,
            "negative_fixed_point": "-19/11",
            "positive_lift_bits": 257,
            "operations": 192
          },
          {
            "word": [
              1,
              1,
              2
            ],
            "modulus": 62208,
            "repetitions": 1,
            "negative_fixed_point": "-19/11",
            "positive_lift_bits": 18,
            "operations": 3
          },
          {
            "word": [
              1,
              1,
              2
            ],
            "modulus": 62208,
            "repetitions": 8,
            "negative_fixed_point": "-19/11",
            "positive_lift_bits": 48,
            "operations": 24
          },
          {
            "word": [
              1,
              1,
              2
            ],
            "modulus": 62208,
            "repetitions": 64,
            "negative_fixed_point": "-19/11",
            "positive_lift_bits": 272,
            "operations": 192
          },
          {
            "word": [
              1,
              1,
              2
            ],
            "modulus": 3869835264,
            "repetitions": 1,
            "negative_fixed_point": "-19/11",
            "positive_lift_bits": 36,
            "operations": 3
          },
          {
            "word": [
              1,
              1,
              2
            ],
            "modulus": 3869835264,
            "repetitions": 8,
            "negative_fixed_point": "-19/11",
            "positive_lift_bits": 64,
            "operations": 24
          },
          {
            "word": [
              1,
              1,
              2
            ],
            "modulus": 3869835264,
            "repetitions": 64,
            "negative_fixed_point": "-19/11",
            "positive_lift_bits": 286,
            "operations": 192
          },
          {
            "word": [
              1,
              1,
              2
            ],
            "modulus": 14975624970497949696,
            "repetitions": 1,
            "negative_fixed_point": "-19/11",
            "positive_lift_bits": 68,
            "operations": 3
          },
          {
            "word": [
              1,
              1,
              2
            ],
            "modulus": 14975624970497949696,
            "repetitions": 8,
            "negative_fixed_point": "-19/11",
            "positive_lift_bits": 95,
            "operations": 24
          },
          {
            "word": [
              1,
              1,
              2
            ],
            "modulus": 14975624970497949696,
            "repetitions": 64,
            "negative_fixed_point": "-19/11",
            "positive_lift_bits": 320,
            "operations": 192
          },
          {
            "word": [
              1,
              1,
              1,
              2
            ],
            "modulus": 6,
            "repetitions": 1,
            "negative_fixed_point": "-65/49",
            "positive_lift_bits": 8,
            "operations": 4
          },
          {
            "word": [
              1,
              1,
              1,
              2
            ],
            "modulus": 6,
            "repetitions": 8,
            "negative_fixed_point": "-65/49",
            "positive_lift_bits": 42,
            "operations": 32
          },
          {
            "word": [
              1,
              1,
              1,
              2
            ],
            "modulus": 6,
            "repetitions": 64,
            "negative_fixed_point": "-65/49",
            "positive_lift_bits": 323,
            "operations": 256
          },
          {
            "word": [
              1,
              1,
              1,
              2
            ],
            "modulus": 62208,
            "repetitions": 1,
            "negative_fixed_point": "-65/49",
            "positive_lift_bits": 19,
            "operations": 4
          },
          {
            "word": [
              1,
              1,
              1,
              2
            ],
            "modulus": 62208,
            "repetitions": 8,
            "negative_fixed_point": "-65/49",
            "positive_lift_bits": 53,
            "operations": 32
          },
          {
            "word": [
              1,
              1,
              1,
              2
            ],
            "modulus": 62208,
            "repetitions": 64,
            "negative_fixed_point": "-65/49",
            "positive_lift_bits": 334,
            "operations": 256
          },
          {
            "word": [
              1,
              1,
              1,
              2
            ],
            "modulus": 3869835264,
            "repetitions": 1,
            "negative_fixed_point": "-65/49",
            "positive_lift_bits": 34,
            "operations": 4
          },
          {
            "word": [
              1,
              1,
              1,
              2
            ],
            "modulus": 3869835264,
            "repetitions": 8,
            "negative_fixed_point": "-65/49",
            "positive_lift_bits": 71,
            "operations": 32
          },
          {
            "word": [
              1,
              1,
              1,
              2
            ],
            "modulus": 3869835264,
            "repetitions": 64,
            "negative_fixed_point": "-65/49",
            "positive_lift_bits": 349,
            "operations": 256
          },
          {
            "word": [
              1,
              1,
              1,
              2
            ],
            "modulus": 14975624970497949696,
            "repetitions": 1,
            "negative_fixed_point": "-65/49",
            "positive_lift_bits": 69,
            "operations": 4
          },
          {
            "word": [
              1,
              1,
              1,
              2
            ],
            "modulus": 14975624970497949696,
            "repetitions": 8,
            "negative_fixed_point": "-65/49",
            "positive_lift_bits": 103,
            "operations": 32
          },
          {
            "word": [
              1,
              1,
              1,
              2
            ],
            "modulus": 14975624970497949696,
            "repetitions": 64,
            "negative_fixed_point": "-65/49",
            "positive_lift_bits": 384,
            "operations": 256
          },
          {
            "word": [
              1,
              2,
              1,
              2,
              1
            ],
            "modulus": 6,
            "repetitions": 1,
            "negative_fixed_point": "-319/115",
            "positive_lift_bits": 8,
            "operations": 5
          },
          {
            "word": [
              1,
              2,
              1,
              2,
              1
            ],
            "modulus": 6,
            "repetitions": 8,
            "negative_fixed_point": "-319/115",
            "positive_lift_bits": 59,
            "operations": 40
          },
          {
            "word": [
              1,
              2,
              1,
              2,
              1
            ],
            "modulus": 6,
            "repetitions": 64,
            "negative_fixed_point": "-319/115",
            "positive_lift_bits": 448,
            "operations": 320
          },
          {
            "word": [
              1,
              2,
              1,
              2,
              1
            ],
            "modulus": 62208,
            "repetitions": 1,
            "negative_fixed_point": "-319/115",
            "positive_lift_bits": 23,
            "operations": 5
          },
          {
            "word": [
              1,
              2,
              1,
              2,
              1
            ],
            "modulus": 62208,
            "repetitions": 8,
            "negative_fixed_point": "-319/115",
            "positive_lift_bits": 71,
            "operations": 40
          },
          {
            "word": [
              1,
              2,
              1,
              2,
              1
            ],
            "modulus": 62208,
            "repetitions": 64,
            "negative_fixed_point": "-319/115",
            "positive_lift_bits": 463,
            "operations": 320
          },
          {
            "word": [
              1,
              2,
              1,
              2,
              1
            ],
            "modulus": 3869835264,
            "repetitions": 1,
            "negative_fixed_point": "-319/115",
            "positive_lift_bits": 35,
            "operations": 5
          },
          {
            "word": [
              1,
              2,
              1,
              2,
              1
            ],
            "modulus": 3869835264,
            "repetitions": 8,
            "negative_fixed_point": "-319/115",
            "positive_lift_bits": 85,
            "operations": 40
          },
          {
            "word": [
              1,
              2,
              1,
              2,
              1
            ],
            "modulus": 3869835264,
            "repetitions": 64,
            "negative_fixed_point": "-319/115",
            "positive_lift_bits": 479,
            "operations": 320
          },
          {
            "word": [
              1,
              2,
              1,
              2,
              1
            ],
            "modulus": 14975624970497949696,
            "repetitions": 1,
            "negative_fixed_point": "-319/115",
            "positive_lift_bits": 69,
            "operations": 5
          },
          {
            "word": [
              1,
              2,
              1,
              2,
              1
            ],
            "modulus": 14975624970497949696,
            "repetitions": 8,
            "negative_fixed_point": "-319/115",
            "positive_lift_bits": 118,
            "operations": 40
          },
          {
            "word": [
              1,
              2,
              1,
              2,
              1
            ],
            "modulus": 14975624970497949696,
            "repetitions": 64,
            "negative_fixed_point": "-319/115",
            "positive_lift_bits": 512,
            "operations": 320
          }
        ],
        "octave_examples": [
          {
            "word": [
              1,
              2,
              2
            ],
            "D": 5,
            "gcd": 1,
            "min": "23/5",
            "max": "37/5",
            "swapped_positions": [
              0,
              1
            ],
            "numerator_gap": 6
          },
          {
            "word": [
              2,
              1,
              2
            ],
            "D": 5,
            "gcd": 1,
            "min": "23/5",
            "max": "37/5",
            "swapped_positions": [
              0,
              1
            ],
            "numerator_gap": 6
          },
          {
            "word": [
              2,
              2,
              1
            ],
            "D": 5,
            "gcd": 1,
            "min": "23/5",
            "max": "37/5",
            "swapped_positions": [
              0,
              1
            ],
            "numerator_gap": 6
          },
          {
            "word": [
              1,
              2,
              2,
              2
            ],
            "D": 47,
            "gcd": 1,
            "min": "101/47",
            "max": "175/47",
            "swapped_positions": [
              0,
              1
            ],
            "numerator_gap": 18
          },
          {
            "word": [
              2,
              1,
              2,
              2
            ],
            "D": 47,
            "gcd": 1,
            "min": "101/47",
            "max": "175/47",
            "swapped_positions": [
              0,
              1
            ],
            "numerator_gap": 18
          },
          {
            "word": [
              2,
              2,
              1,
              2
            ],
            "D": 47,
            "gcd": 1,
            "min": "101/47",
            "max": "175/47",
            "swapped_positions": [
              0,
              1
            ],
            "numerator_gap": 18
          },
          {
            "word": [
              2,
              2,
              2,
              1
            ],
            "D": 47,
            "gcd": 1,
            "min": "101/47",
            "max": "175/47",
            "swapped_positions": [
              0,
              1
            ],
            "numerator_gap": 18
          },
          {
            "word": [
              1,
              2,
              1,
              2,
              2
            ],
            "D": 13,
            "gcd": 1,
            "min": "319/13",
            "max": "557/13",
            "swapped_positions": [
              2,
              3
            ],
            "numerator_gap": 48
          }
        ],
        "gi_reports": {
          "affine_transport": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "algebra",
              "variables": [
                "A",
                "B",
                "x",
                "D"
              ],
              "relation": "=",
              "expression": "(- (+ (* 3 (+ (* A x) B)) D) (+ (* 3 A x) (* 3 B) D))"
            },
            "scope": "Specified polynomial identity or inequality over real assignments.",
            "verdict": "PROVED",
            "evidence": {
              "variables": [
                "A",
                "B",
                "x",
                "D"
              ],
              "relation": "=",
              "expression": "(- (+ (* 3 (+ (* A x) B)) D) (+ (* 3 A x) (* 3 B) D))",
              "mode": "identity"
            },
            "sha256": "11b31041316fea9b288b15655adddebec8efb37a912ca867e5bebe790d3bdc3d"
          },
          "growth_ceiling_polynomial": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "real",
              "coefficients": [
                "-32768",
                "1"
              ],
              "domain": {
                "kind": "ray",
                "lower": "32768"
              }
            },
            "scope": "Univariate rational polynomial on the specified real domain.",
            "verdict": "PROVED",
            "evidence": {
              "coefficients": [
                "-32768",
                "1"
              ],
              "domain": {
                "kind": "ray",
                "lower": "32768"
              },
              "mode": "nonnegative",
              "scale": "1",
              "square": [
                "1"
              ],
              "odd": [
                "0",
                "1"
              ],
              "variations": [
                0,
                0
              ]
            },
            "sha256": "1d325d83068a667f5749ee8b8612ce962fc45b1185ed5a9d98df3a9ba46d3b21"
          },
          "unrepaired_implication": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(implies BadOrbit SingularLimit)"
              ],
              "goal": "(not BadOrbit)"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "DISPROVED",
            "evidence": {
              "axioms": [
                "(implies BadOrbit SingularLimit)"
              ],
              "goal": "(not BadOrbit)",
              "kind": "countermodel",
              "evidence": {
                "size": 1,
                "functions": {},
                "predicates": {
                  "BadOrbit": [
                    1
                  ],
                  "SingularLimit": [
                    1
                  ]
                }
              }
            },
            "sha256": "8909fb75c1b54e930664303db9b1a9b9a5730a67f6fb8ea6595813062d4784a3"
          },
          "conditional_closure": {
            "schema": "agent-gi11-v1",
            "claim": {
              "kind": "logic",
              "axioms": [
                "(implies BadOrbit SingularLimit)",
                "(not SingularLimit)"
              ],
              "goal": "(not BadOrbit)"
            },
            "scope": "Classical first-order consequence of exactly the supplied axioms.",
            "verdict": "PROVED",
            "evidence": {
              "axioms": [
                "(implies BadOrbit SingularLimit)",
                "(not SingularLimit)"
              ],
              "goal": "(not BadOrbit)",
              "kind": "tableau",
              "evidence": [
                {
                  "index": 0,
                  "term": null,
                  "children": [
                    1,
                    4
                  ]
                },
                {
                  "index": 1,
                  "term": null,
                  "children": [
                    2
                  ]
                },
                {
                  "index": 2,
                  "term": null,
                  "children": [
                    3
                  ]
                },
                {
                  "close": true
                },
                {
                  "index": 1,
                  "term": null,
                  "children": [
                    5
                  ]
                },
                {
                  "close": true
                }
              ]
            },
            "sha256": "03cc0ca7860f79393d12959403665793a258222033304088755463eb5d00db60"
          }
        },
        "source_sha256": {
          "CornfieldLabs_Collatz_Arithmetic_Transport.py": "38f6dbc3e7cf36bc73451c1eb0e55130a6f7401cee20b045a0d776180ed8330e",
          "CornfieldLabs_Ramanujan_Protocol.py": "c7b4ab96aec44b17946a09d80f23a3cb2a4a85e7689daee8babdc1c901ee9629",
          "CornfieldLabs_Collatz_Spectral_Carry_Closure.py": "571d84fbea440bfc92ad2db942e7ab9d8d2a544d88a22c2151062188b5510029",
          "agent_gi_conjecture_generator.py": "d27a5eb1e6ce177bcdab1807fb70ca68a733eb82657d8137883db8e1187ac0ce"
        },
        "scope": "Exact sparse ternary endpoint theorem, single-octave cycle exclusion, and finite modular obstruction; GI logic abstraction only. Universal Collatz OPEN."
      },
      "sha256": "206a56d8a8c1e95022b7c38277d176d78800ae17ea2581c1572b83438495bd64"
    }
  ],
  "pin": "206a56d8a8c1e95022b7c38277d176d78800ae17ea2581c1572b83438495bd64"
}
"""

# ========================================================================
# COLLATZ_Z_RESULTS.txt
FILES['COLLATZ_Z_RESULTS.txt'] = r"""Altered ledger rejected
{
  "small_odd_first_descents": 16383,
  "exact_cardinality_bounds": 39,
  "enumerated_low_sum_words": 94002,
  "independent_residue_replays": 1780,
  "positive_inverse_checks": 6144,
  "arbitrary_endpoint_checks": 2048,
  "cylinder_checks": 2048,
  "window_mass_checks": 20480,
  "actual_low_sum_endpoint_checks": 451660,
  "random_orbits": 4096,
  "non_descent_prefix_checks": 9975,
  "negative_rational_lift_controls": 60,
  "lifted_operations": 4380,
  "octave_candidate_words": 8188,
  "primitive_narrow_rational_cycles": 147,
  "gi_verified_reports": 4,
  "gi_tamper_rejections": 4
}
R | beta | Haar density upper | endpoint mass lower | unit TV lower
32 8/5 0.0261516159 0.064000000 0.024772576
64 8/5 0.00421917492 0.040000000 0.033671238
128 8/5 0.00015468787 0.027532468 0.027300436
256 8/5 7.8449165e-07 0.027532468 0.027531291
512 8/5 2.85059356e-11 0.027532468 0.027532467
1024 8/5 1.9962932e-20 0.025951220 0.025951220
2048 8/5 1.38423267e-38 0.025158666 0.025158666
4096 8/5 2.51000445e-74 0.025158666 0.025158666
32 13/8 0.0679942014 0.108571429 0.006580126
64 13/8 0.0289716678 0.086829268 0.043371767
128 13/8 0.00740983631 0.075555556 0.064440801
256 13/8 0.000684151331 0.069813665 0.068787438
512 13/8 8.24011837e-06 0.066915888 0.066903528
1024 13/8 1.68966485e-09 0.065460218 0.065460216
2048 13/8 1.00448763e-16 0.064730679 0.064730679
4096 13/8 5.01989963e-31 0.064365482 0.064365482
32 41/25 0.0679942014 0.108571429 0.006580126
64 41/25 0.0289716678 0.086829268 0.043371767
128 41/25 0.0191192073 0.086829268 0.058150457
256 41/25 0.0117530353 0.086829268 0.069199715
512 41/25 0.00627496839 0.086829268 0.077416816
1024 41/25 0.00252838167 0.086829268 0.083036696
2048 41/25 0.0002265213 0.086132723 0.085792941
4096 41/25 6.58890754e-06 0.086132723 0.086122840
GI: {'affine_transport': 'PROVED', 'growth_ceiling_polynomial': 'PROVED', 'unrepaired_implication': 'DISPROVED', 'conditional_closure': 'PROVED'}
PIN 206a56d8a8c1e95022b7c38277d176d78800ae17ea2581c1572b83438495bd64
elapsed_seconds 3.1322962019999068
PASS 206a56d8a8c1e95022b7c38277d176d78800ae17ea2581c1572b83438495bd64
elapsed_seconds 2.8789937739998095
"""

# ========================================================================
# README_COLLATZ_ADAPTIVE_EQUILIBRIUM.md
FILES['README_COLLATZ_ADAPTIVE_EQUILIBRIUM.md'] = r"""# CornfieldLabs Collatz Omega — Adaptive Equilibrium Closure

Research prototype. Universal proof status: **OPEN**. This document distinguishes exact mathematical statements, finite replay, and the remaining unproved obligation. No claim of publication priority is made.

## 1. Adaptive partitions with arbitrary block lengths

Write `U(x)=(3x+1)/2^a`, where x is a positive odd integer and a=v2(3x+1). A finite valuation word w=(a_0,...,a_(l-1)) has total S and intercept

    B(w) = sum_{j=0}^{l-1} 3^(l-1-j) 2^S_j,
    S_j = sum_{i<j} a_i.

The affine block is `F(x)=(3^l x+B)/2^S`. If `2^S>3^l`, put

    q=3^l/2^S in (0,1),  E=B/(2^S-3^l)>0.

Then `F(x)=q x+(1-q)E`.

**Theorem.** If an actual positive orbit admits an infinite consecutive partition into nonempty coefficient-contracting blocks with all E<=C, then it is eventually periodic. If all positive odd integers <=C are known to reach 1, it reaches 1. This holds for arbitrary lengths and slopes; no uniform contraction rate or product assumption is needed.

Proof: At block boundaries, if x>C then F(x)<x, so the positive integer boundary values strictly decrease until they enter [1,C]. If x<=C then F(x)<=C. Infinite boundary values in a finite region force repetition, and deterministic iteration gives eventual periodicity. If the finite region is verified, the trajectory reaches 1. QED.

**Equivalence, not a universal proof:** Collatz is equivalent to the assertion that every positive odd start admits such a partition with C=1. The forward direction follows by taking the entire first segment ending at 1 as a single block (if x>1, q*x+B/2^S=1 implies q<1 and E<1) and then repeating the single valuation-two block at 1. The reverse direction is the theorem. Thus a proposed universal existence theorem for these partitions is itself equivalent to Collatz. It must not be assumed as an easier established statement.

## 2. Exact reverse-reserve identity

For the first k odd operations define the nonempty suffix products

    Q_(k,r)=3^r/2^(a_(k-r)+...+a_(k-1)),  1<=r<=k,
    M_k=sum_{r=1}^k Q_(k,r),  P_k=Q_(k,k),
    H_k=max_{1<=r<=k} (r+1)^2 Q_(k,r).

Here M is a total arithmetic memory and H is a weighted maximum, called the suffix envelope. These are not independent state variables of a new physical model; they are exact functions of the valuation word. The identity

    x_k = n P_k + M_k/3

follows by expanding the affine iteration. Equivalently, with q=3/2^a_k,

    P_(k+1)=q P_k,  M_(k+1)=q(1+M_k),  P_0=1, M_0=0.

For k>=1 we have

    M_k/3 <= x_k <= (n+1/3) M_k,
    P_k <= H_k/(k+1)^2,
    M_k < (3/4) H_k.

For the last inequality, use sum_{r>=1}(r+1)^(-2) < 1/4 + sum_{r>=2} 1/[r(r+1)] = 3/4. All of these are ordinary real inequalities with exact rational evaluations on finite words.

**Theorem (summable suffix closure).** If H_k<=16 and n P_k<1 at any nonempty prefix, then x_k<5 and the positive odd endpoint belongs to {1,3}. Both reach 1 (3 -> 5 -> 1 under U). In particular, if H_k<=16 for arbitrarily late k, then n P_k<=16n/(k+1)^2<1 eventually along those indices, so the orbit reaches 1. No uniform bound on the gaps between those indices is required. This condition includes neither a statistical independence nor a fixed-block assumption.

The argument works for any fixed finite H bound to establish eventual periodicity, because the identity yields a bounded subsequence of integer states. More generally, boundedness along a subsequence of M_k is equivalent to eventual periodicity: one direction follows from x_k<=(n+1/3)M_k, the other from M_k<=3x_k and boundedness of an eventually periodic trajectory. Thus any nonperiodic positive trajectory has M_k -> infinity and H_k -> infinity. This is a necessary condition, not a proof that divergence is impossible.

There is an exact converse for the threshold 16: any orbit reaching 1 has eventually constant H_k=49*(3/4)^6=35721/4096. Indeed its valuations are eventually all two. Within the all-two tail the maximum of (r+1)^2*(3/4)^r is attained at r=6, by the ratio of consecutive terms. Any suffix crossing the finite preperiod has product equal to a fixed suffix product of that preperiod times (3/4)^L, where L is the length of the all-two tail. Its weighted value goes to zero as L grows, since its length is at most L plus the fixed preperiod length. Hence H_k equals that maximum for all sufficiently large k.

Combining both directions: the individual orbit reaches 1 if and only if H_k<=16 at arbitrarily late indices. This is an exact criterion, not yet a universal theorem of occurrence. If the orbit never reaches 1, then H_k>16 at every sufficiently late index, including for any hypothetical nontrivial positive cycle. More generally x_k < H_k*(n/(k+1)^2+1/4), so a nonperiodic positive orbit has an unbounded envelope, and a nontrivial periodic orbit may sustain a bounded envelope above the threshold.

## 3. An infinite critical-mean family eliminated by adaptive suffix closure

For each L=2^i, i=0,1,..., construct a formal block

    w_L=(1,...,1,A_L) of length L,
    S_L=ceil(log2(3^L*(L+1)^2)),
    A_L=S_L-L+1.

A_L is positive. Compute S_L by integer bit length of 3^L*(L+1)^2-1 (no approximate logarithms). The full block product is at most (L+1)^(-2). Every nonempty suffix of length r<=L includes the last valuation A_L, so its product is the full product times (2/3)^(L-r). It is at most (r+1)^(-2). A suffix of a concatenation of complete blocks consists of complete blocks and possibly one partial suffix. Its product is bounded by the product of (r_i+1)^(-2), which is at most (r+1)^(-2) since product(r_i+1)>=1+sum r_i. Hence H_k<=1 at each reset endpoint k=2^(i+1)-1.

If one fixed positive integer n realized this entire infinite word, then at every reset endpoint

    1<=x_k=nP_k+M_k/3 < n/(k+1)^2+1/4,

requiring n>3(k+1)^2/4. The right side grows without bound. Contradiction. Thus every finite prefix has a valid positive integer realization (from the exact arithmetic-cylinder theorem), but the whole word does not.

This example has arbitrarily long runs of valuation 1, so no eventual fixed-length aligned contracting partition exists for its formal word, regardless of phase. It also has limsup of cumulative mean valuation equal to log2(3): each block's sum equals L*log2(3)+2log2(L+1)+O(1); at endpoints the total excess is O(i^2) versus exponentially growing length. Between endpoints all newly appended valuations until the last one equal 1, lowering the mean. Therefore a strict positive limsup mean excess does not explain its exclusion. The summable suffix criterion excludes this family directly. It does not establish that all formal nonconvergent words have such reset endpoints.

## 4. Cycles

For a specified nonempty periodic valuation word w with P<1, the formal positive rational fixed point is

    x=M/(3(1-P)).

It is an integer cycle exactly when this rational is a positive integer (the affine congruence gives exact valuations at each step). In the audit each candidate's rational cycle is replayed and its valuations checked. This formula is the same affine divisibility criterion as in earlier versions, in suffix coordinates. It is not a universal exclusion.

If all suffixes of one rotation have total valuation at least twice their length, then Q_r<=(3/4)^r and P<=(3/4)^k. Consequently M<=3(1-(3/4)^k), giving x<=1. A positive integer fixed point must equal 1, whose exact word is all twos. This is a scoped control, also implied by the mean condition at full length; it is not an improvement on known global cycle-length bounds. More generally the threshold-16 suffix theorem would rule out a nontrivial cycle if arbitrarily late good endpoints existed. No such guarantee is proved.

## 5. Reproducibility and scope

Run in the bundle directory with Python 3:

    python CornfieldLabs_Collatz_Adaptive_Equilibrium.py audit --out new.json
    python CornfieldLabs_Collatz_Adaptive_Equilibrium.py verify COLLATZ_ADAPTIVE_EVIDENCE.json --pin 0b926ae57217956e0757e6990f2cbf4207507dde5bb3f6d7689bea6c7b69a9ae

All numeric certificate tests use integers or exact fractions. The finite audit has 2,336 positive odd starting values, 224,256 online identity checks, 18,688 independent suffix checks, 6,430 small-endpoint certificates (some on already-converged trajectories), 10 reset endpoints, 3,012 variable-length block checks, 21,844 cycle candidate words and three verified Agent GI reports. Seven integral words are the repeated trivial all-two word, one at each tested length. These are finite candidate-word checks, not distinct nontrivial cycles or a new cycle-length record.

The supplied Agent GI kernel checks an algebraic rearrangement and two abstract logical implications. The negative report shows that `HasBoundedPartition -> Converges` alone does not imply `Converges`. It is an abstract model of the logical premises, not an actual Collatz counterexample. The positive conditional report verifies implication composition assuming good endpoints exist, not their universal occurrence. Three altered reports and one altered ledger were rejected. The independent deterministic replay reruns the audit and compares it to the pinned evidence; it is not an independently authored formal proof of Collatz.

Remaining obligation: show that H_k<=16 at arbitrarily late indices for every positive odd start, or obtain an independent argument excluding both eventual nontrivial periodicity and nonperiodic growth. The adaptive partition argument alone cannot establish this. The numerical tests and mathematical equivalences do not close that obligation. Peer review is not the reason for the OPEN status.
"""

# ========================================================================
# README_COLLATZ_ARITHMETIC_BURST_EXTINCTION.md
FILES['README_COLLATZ_ARITHMETIC_BURST_EXTINCTION.md'] = r"""# CornfieldLabs Collatz Omega — Arithmetic Burst Extinction

**Status: OPEN.** This extension proves a constructive finite-word completion theorem and an almost-sure burst exponent theorem in the independent geometric valuation model. It tests the proposed route of bounding the normalized relative reserve from Spectral Memory Collapse. The probabilistic theorem is NOT an assertion about a fixed positive integer orbit. No publication-priority claim is made.

## 1. Every finite valuation word has infinitely many convergent realizations

Let U(x)=(3x+1)/2^a for positive odd x, where a=v2(3x+1). Let w=(a_0,...,a_(R-1)) be ANY finite word of positive integers. Put S=sum w, D=2^S, A=3^R, and let B be the intercept of the composition, so that

    D U^R(x)=A x+B

whenever the word is realized. The endpoint must have ternary residue c=B D^(-1) mod A, chosen in [0,A). We will choose a particular positive odd endpoint that maps directly to one under U:

    y=(4^k-1)/3,       U(y)=1,       v2(3y+1)=2k.

To enforce the endpoint residue, solve

    4^k = 1+3c mod 3^(R+1).

The multiplicative order of 4 modulo 3^(R+1) is exactly 3^R. Indeed, induction using the binomial formula gives

    4^(3^j) = 1+3^(j+1) mod 3^(j+2).

Cubing proves the induction step; the order divides 3^R by the displayed congruence and cannot divide 3^(R-1). Its cyclic subgroup therefore equals the 3^R-element group of residues congruent to 1 modulo 3. Thus there is a unique k modulo 3^R, and we choose 1<=k<=3^R, replacing the zero residue by 3^R. For R=0 take k=1. The code lifts the exponent one ternary digit at a time using three modular exponentiation tests at each level.

For any t>=0 replace k by k+t*3^R. This preserves the endpoint congruence. Reverse the word by applying x=(2^a*y-1)/3 at each step. All predecessors are integral: for the last step the endpoint congruence modulo 3 forces 2^a*y=1 mod 3. The affine concatenation identity then gives the preceding endpoint congruence modulo 3^(R-1); repeat inductively. Every predecessor is odd, and positive because its numerator is at least one and divisible by three. The valuation at that predecessor is exactly a, because the chosen endpoint is odd. This proves

    n=(2^S*y-B)/3^R is a positive odd integer,
    U^R(n)=y, U^(R+1)(n)=1.

In particular there is a witness with terminal valuation at most 2*3^R and

    n < 2^S * 4^(3^R) / 3^(R+1).

As t grows, n strictly increases without bound. Thus every finite valuation cylinder contains infinitely many known convergent starts. This does NOT show all members of any cylinder converge. Each finite word has a unique odd residue class modulo 2^(S+1), from the affine congruence A*x+B=D mod 2D. The basin of one is therefore dense in the odd 2-adic cylinder topology. Density is not equality. In the ordinary positive integers, the result is constructive, not probabilistic.

Example: w=(1,1,1), k=14 yields the odd orbit

    26512143 -> 39768215 -> 59652323 -> 89478485 -> 1.

The last accelerated operation removes 28 factors of two. Other smaller witnesses may exist; this construction does not minimize starting height.

## 2. Exact maximal excursion inequality in the reference model

In the classical independent geometric reference model let A_i be independent with Q(A_i=a)=2^(-a), a>=1. Define

    P_0=1, P_j=3^j/2^(A_0+...+A_(j-1)).

E_Q(3/2^A)=3*sum_(a>=1)4^(-a)=1, so P_j is a nonnegative martingale. Its mean log-base-two drift is log_2(3)-2<0. Introduce the tilted product measure Q* with

    Q*(A=a)=3*4^(-a).

Its mean valuation is 4/3, and its log-base-two drift log_2(3)-4/3>0. For B>1 let tau be the first j with P_j>=B. On a first-hit word of length j, its probability under Q* equals P_j times its probability under Q. At the first hit, B<=P_tau<(3/2)B because each multiplier is at most 3/2. For any finite horizon L, sum over disjoint first-hit words:

    (2/(3B))*Q*(tau<=L) <= Q(tau<=L) <= Q*(tau<=L)/B.

By the strong law of large numbers, Q*(tau<infinity)=1. Monotone convergence therefore gives the sharp-order infinite-horizon estimate

    2/(3B) <= Q(sup_j P_j>=B) <= 1/B.                    (1)

These are probabilities on formal valuation words, NOT probabilities asserted for the successive valuations of a fixed positive integer. The upper bound follows from the martingale maximal inequality as well. For L=ceil(8 log_2 B), Q*(tau<=L) tends to one as B tends to infinity: the strong law implies that log_2 P_L/L tends to log_2(3)-4/3>1/8. In particular Q(tau<=L)>=1/(3B) for all sufficiently large B.

The exact dynamic program aggregates counts of first-hit words by length j and sum s, not by random sampling. At time j a word of sum s can be pruned only when even all remaining valuations 1 cannot reach B by L. Thus s<=floor(log_2(3^L/B))-(L-j) suffices to retain every word that can first hit by L. Every earlier hit could be extended with ones to exceed B at L, so this pruning is valid at all intermediate times. Each first-hit word contributes 2^(-s) under Q and 3^j 2^(-2s) under Q*. Fractions are exact. Displayed decimals are rounded.

## 3. Almost-sure normalized burst exponent is one

Use the normalized reserve introduced in Spectral Memory Collapse:

    C_N(1)=max_(0<=i<=j<=N) (P_j/P_i)*(i+1)/(j+1).

The following theorem explains why the proposed universal integer-orbit burst upper bound cannot be obtained by simply substituting the usual independent reference model.

    Q-almost surely, lim_(N->infinity) log C_N(1)/log N = 1.     (2)

Proof (upper bound): for any i, the future relative product P_j/P_i has the law of the original product. Dropping the normalization, applying (1) and a union bound yields Q(C_N(1)>=B)<=(N+1)/B. For N=2^m and B=N^(1+epsilon), these probabilities are summable in m for every epsilon>0. The first Borel-Cantelli lemma proves limsup<=1+epsilon along dyadic horizons. Monotonicity of C_N(1) extends this to all N.

Proof (lower bound): fix 0<epsilon<1, use dyadic N, set B=N^(1-epsilon), and divide the last half of the N valuations into disjoint full blocks of length L=ceil(8 log_2 B). In each independent block, the probability that the relative coefficient product first reaches B is at least 1/(3B) for sufficiently large N by Section 2. There are floor((N/2)/L) such blocks. The probability that all fail is at most exp(-floor((N/2)/L)/(3B)), summable on dyadic N because its exponent is of order -N^epsilon/log N. A successful block has i>=N/2 and j<=N, hence (i+1)/(j+1)>=1/2. Borel-Cantelli gives C_N(1)>=B/2 eventually on dyadic N, and monotonicity extends the resulting liminf>=1-epsilon to all N. Intersect the probability-one sets for a sequence of positive rational epsilons tending to zero. QED.

Compare with the necessary lower exponent 0.05268085860797 from the previous integer-orbit packing argument. The reference model has exponent 1 even though its *global* log coefficient drift is negative. Large bursts do not themselves certify divergence. This does not contradict the desired upper bound on actual convergent integer orbits: those are eventually all valuation two and have bounded relative reserve. The set of all words generated by positive integers is countable and has reference probability zero, because each infinite word has probability at most lim_(R->infinity)2^(-R)=0. No almost-sure conclusion can simply be applied to that exceptional set.

## 4. Actual integers have arbitrarily large finite expansion bursts

For any r>=1, take n=2^(r+1)-1. Direct substitution shows that its first r odd valuations are all one, with x_j=3^j*2^(r+1-j)-1 for 0<=j<=r. Consequently

    C_r(1) >= (3/2)^r/(r+1).

Moreover, Section 1 constructs infinitely many starts with exactly the same finite all-one prefix that are certified to reach one. Thus a bound that is uniform over n and grows only polynomially in the finite horizon cannot hold for C_N(1). This does not disprove a bound whose constant or onset depends on the fixed starting integer.

## 5. Cycle shadows and the limitation of finite observation

For any finite valuation word w of length k, S=sum w, B(w)>0 and 2^S>3^k, the rational fixed point is z=p/q=B(w)/(2^S-3^k) in lowest terms. The denominator and numerator are odd (B(w) is odd and 2^S-3^k is odd). Its prescribed rational orbit has odd numerator and denominator at each step: successive rotated fixed-point numerators are odd and the recurrence 2^a z_next=3z+1 holds. Consider the repeated word w^r. Applying Section 1 gives infinitely many convergent positive integer shadows n that realize all r repetitions. Since z and n satisfy the same finite valuation cylinder modulo 2^(rS+1),

    2^(rS+1) divides q*n-p.

If n!=z, this gives the exact real separation bound

    |n-z| >= 2^(rS+1)/q.

If z were a nontrivial positive integer cycle point, no convergent shadow could equal z, so every such shadow is distinct and exponentially far from z in the real metric as r increases, while agreeing with it to increasing binary precision. This explains why finite-period shadowing cannot exclude an actual integer cycle. It is a cycle-shadow theorem, not a proof that all rational cycle denominators exceed one, nor a new lower bound on possible integer cycle periods.

## 6. Audit and Agent GI

The exact audit executed the supplied, unchanged Agent GI source on a simple polynomial identity, an abstract logical challenge to the invalid implication from cylinder density to universal convergence, and a conditional two-case closure. Expected verdicts PROVED, DISPROVED, PROVED were verified. Three altered reports and one altered ledger were rejected. The GI checks are limited to those propositions; it did not formally prove the probabilistic or number-theoretic theorems above. The negative logical report is not a Collatz counterexample.

Audit: 21,845 valuation-prefix certificates including the empty word (167,481 replayed accelerated steps), 341 second-witness checks, 24 larger-prefix checks, 11 explicit all-one burst checks through length 1,024, 16 exact first-passage certificates, 194 rational cycle shadow checks, 128 reference-model samples totaling 2,785,280 operations. The last samples use floating point only for display. All certificate decisions use exact integers or fractions. Full deterministic replay passed.

Reproduce in the bundle directory, Python 3, standard library:

    python CornfieldLabs_Collatz_Arithmetic_Burst_Extinction.py audit --out new.json
    python CornfieldLabs_Collatz_Arithmetic_Burst_Extinction.py verify COLLATZ_BURST_EVIDENCE.json --pin 11e5ff0908adb3fa5396cea46dc2bcb6ee40abc4513ba4ef17784f3631f98104

The pinned replay checks reproducibility, not independent authorship. Previous source files are unchanged. The remaining obligation is an integer-specific infinite-time theorem that excludes unbounded trajectories and general nontrivial cycles. The burst route cannot close using the reference distribution alone. No peer-review requirement is involved in this logical gap.

Background: Lagarias's parity-vector correspondence; Polson and Sokolov, *On the Collatz Conjecture: Martingales, Momentum and Continued Fractions*, results by chapter, https://vsokolov.org/books/collatz/results.html (geometric product martingale). The explicit constructions and proofs are supplied here for scrutiny; publication priority has not been established.
"""

# ========================================================================
# README_COLLATZ_ARITHMETIC_EXTINCTION.md
FILES['README_COLLATZ_ARITHMETIC_EXTINCTION.md'] = r"""# CornfieldLabs Collatz Omega Delta — Arithmetic Extinction

An additive research extension of Recursive Arithmetic Closure. Exact results on finite residue partitions and an infinite class of inadmissible parity trajectories. Universal Collatz convergence remains OPEN. The program imports only the evidence-chain utilities from the existing Ramanujan Protocol; it does not invoke Agent GI or SAT engines. No existing source is modified.

## 1. Parity words and exact block budgets

Let T(x)=x/2 on even integers and T(x)=(3x+1)/2 on odd integers. A prescribed nonempty parity word w of length p has affine map f(x)=(Ax+B)/D, where A=3^o, D=2^p, B>=0, and o counts odd steps. For each word there is exactly one compatible residue class modulo D. To see this, start with the empty word and lift a compatible residue r modulo 2^k to either r or r+2^k. The corresponding endpoint values differ by the odd integer A, so the two lifts realize opposite next parities. Induction proves uniqueness and existence. Equivalently the residue is -B/A modulo D, since A is odd. This is classical Collatz parity-vector coding.

Put C=(A-D)n+B. For any r>=1, formal composition gives

    f^r(n)-n = C * (A^(r-1)+A^(r-2)D+...+D^(r-1))/D^r.

The parenthesized integer is odd. Consequently f^r(n) is integral exactly when 2^(pr) divides C. By the parity-residue uniqueness statement applied to the repeated word, this is equivalent to the actual trajectory following r complete copies of w. Thus, when C is nonzero, the exact number of consecutive copies beginning at n is floor(v2(C)/p). If C=0, the word repeats forever at its fixed point. For p>0, A cannot equal D. If A>D, B>0 and C>0 for all positive n. In particular an expanding block cannot repeat forever in a positive integer trajectory. This is an elementary consequence of classical affine parity and cycle formulas; no priority claim is made.

## 2. State-dependent seed lower bounds

Suppose a prefix of length s has map x=(A0*n+B0)/2^s. It is followed by r repetitions of an expanding block (A>D). Divisibility and positivity of C give

    (A-D)(A0*n+B0)+2^s B >= 2^(pr+s),

so every positive integer seed realizing that prefix obeys

    n >= ceil((2^(pr+s)-(A-D)B0-2^s B)/((A-D)A0)).

A useful weaker bound independent of prefix parities follows from T^s(n)+1 <= (3/2)^s(n+1), A<=3^p, B<=3^p-2^p (the all-odd word maximizes B). Therefore

    2^(pr+s) <= (3^p-2^p)*3^s*(n+1),
    n+1 > 2^(pr-s-2p).

The final coarse bound uses 3^p-2^p < 2^(2p) and (3/2)^s <= 2^s. It proves an unconditional exclusion theorem: any infinite parity path having expanding repeated blocks with pr-s-2p unbounded above cannot be realized by a positive integer. There is no traversal-depth cap in this theorem.

## 3. Infinite aperiodic arithmetic extinction

Choose alternating blocks 110 and 111, of respective affine maps (9x+5)/8 and (27x+19)/8. In run i>=0 repeat the selected block 4^i+b_i times, where each b_i is independently either 0 or 1. Both block types expand at every nonempty prefix, so no coefficient contraction occurs anywhere along these infinite words. They are all aperiodic, since arbitrarily long all-odd runs alternate with arbitrarily long runs containing zeros. Distinct binary choices give distinct aligned block sequences. There are uncountably many such paths.

For run i, s<=4^i-1+3i, p=3, r>=4^i. The coarse exclusion margin pr-s-2p>=2*4^i-5-3i tends to infinity. Hence NONE of these infinite parity paths has a positive integer seed, even though every finite prefix has infinitely many positive integer representatives. The same construction can follow any finite coefficient-surviving prefix, adding a constant to s. All eventually periodic coefficient-surviving paths are also excluded: a contracting repeated suffix would eventually reduce the prefix coefficient below one, and an expanding repeated suffix is impossible for a positive seed by the block theorem.

These statements do not show that every infinite coefficient-surviving path is excluded. Aperiodic paths without sufficiently long expanding repetitions remain. In addition, non-descent for an ordinary integer can occur despite a coefficient crossing because B can offset the contraction. The finite sieve below handles that issue only through its tested depth. No argument here excludes all nontrivial positive cycles or all unbounded orbits.

## 4. Exact finite exception sieve

Track the affine parameters (A,B,D) and unique residue r for each parity prefix. At its first coefficient crossing A<D, every integer n> B/(D-A) descends immediately. The only possible exceptions are members n>=2 of the residue class up to floor(B/(D-A)). Enumerate them exactly and attempt descent; unresolved exceptions would be retained. If a class has no crossing through the tested depth, retain it as a survivor rather than calling it divergent. Weight each crossing at k by 2^(depth-k) to obtain its contribution to the full residue partition. Independently count survivors using a recurrence on the number of odd steps. These finite tests concern exact stopping-time classes, not a probability that the conjecture is true or false.

The depth-28 run symbolically partitions 268,435,456 classes modulo 2^28. 264,910,870 classes (98.6869894%) have a first coefficient crossing and no positive seed exceptions n>=2. The remaining 3,524,586 classes have no crossing through depth 28. The compressed counting recurrence agrees exactly. This is not a verification record compared with existing Collatz research. It is a finite arithmetic certificate audit of this particular method.

## 5. Reproduction

Place this file and CornfieldLabs_Ramanujan_Protocol.py together. Run:

```
python CornfieldLabs_Collatz_Arithmetic_Extinction.py audit --depth 28 --out NEW_RECORD.json
python CornfieldLabs_Collatz_Arithmetic_Extinction.py repeat 31 111
python CornfieldLabs_Collatz_Arithmetic_Extinction.py verify COLLATZ_EXTINCTION_DELTA_EVIDENCE.json --pin 0a5c960709af30076a870cf98f974a097d6e3da85386a794f123c02e4d8cef42
```

The run performed 65,280 all-word repetition comparisons, 131,072 actual-prefix repetition comparisons, 8,190 rational fixed-point controls, 8,190 small residue checks and six nested expanding-prefix checks (212,738 total, plus the symbolic partition and counting checks). The separate replay passed; a changed ledger was rejected. The test sieve limits depth to 30 for resource reasons, and finite-exception descent has a finite budget, returning unresolved when exhausted. Neither limit is part of the mathematical block theorem. The finite exception enumeration found none in this run, so the exception descent routine was not exercised by that particular sieve. The ledger pin is an integrity fingerprint, not a digital signature. All experiments ran locally.

The precise outstanding obligation is to exclude every possible positive-integer non-descent orbit, not merely the periodic and long-repetition subclasses proved impossible here. No universal proof is asserted.
"""

# ========================================================================
# README_COLLATZ_ARITHMETIC_RIGIDITY.md
FILES['README_COLLATZ_ARITHMETIC_RIGIDITY.md'] = r"""# CornfieldLabs Collatz Omega Sigma — Arithmetic Rigidity

Two complementary attacks on the Collatz conjecture: aperiodic orbit growth and positive cycle exclusion. Universal convergence remains OPEN. This additive module uses the existing Ramanujan Protocol ledger functions; it does not invoke Agent GI or the SAT engines. All previous sources and archives remain unchanged. Standard-library Python.

## 1. An unconditional aperiodic-orbit rigidity theorem

Use the shortcut map T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x. Write x_i=T^i(n), s_j for the number of odd terms among x_0,...,x_{j-1}, and P_j=3^s_j/2^j. If the orbit is not eventually periodic, all x_i are distinct, none is 1, and x_i tends to infinity. For a finite distinct segment with no odd input equal to 1, the exact product is

    x_j = n P_j product_{i<j, x_i odd} (1+1/(3x_i)).

For x>=3, 6 log(1+1/(3x)) <= 2/x < log((x+1)/(x-1)). The last inequality follows from the positive odd-power series for log((1+t)/(1-t)), t=1/x. Sort the s_j distinct odd inputs increasingly. The l-th is at least 2l+1, for l=1,...,s_j. The ratio (x+1)/(x-1) is decreasing, so the comparison product telescopes:

    product_{odd inputs} ((x+1)/(x-1)) <= product_{l=1}^{s_j} ((l+1)/l) = s_j+1.

Consequently

    x_j^6 * 2^(6j) <= n^6 * 3^(6s_j) * (s_j+1).

In particular every aperiodic positive orbit must satisfy s_N >= alpha*N-O_n(log N), where alpha=log(2)/log(3). If P_j is bounded above uniformly, x_j=O_n(j^(1/6)), contradicting the existence of N+1 distinct positive integers among the first N+1 iterates. Thus **every aperiodic positive orbit has an unbounded prefix multiplier**. This argument does not assume repeated parity blocks, random parities, or any statistical model of an individual orbit.

For example, the infinite word with prefix counts s_j=ceil(alpha*j) is aperiodic, because its limiting odd frequency alpha is irrational. All its prefixes satisfy 1<=P_j<3, so no positive integer realizes it. Each finite prefix nonetheless has an admissible residue class modulo 2^j. This is an exact example of arithmetic extinction without using long-block repetition. No assertion about the novelty of this particular word or the standard parity coding is made.

## 2. Entropy and record growth, independent of repetition

Define M_N=max_{0<=i<=N} x_i and H(q)=-q log_2 q-(1-q) log_2(1-q). For any fixed q with 1/2<q<alpha, every nonperiodic positive orbit satisfies

    M_N >= c(q,n) N^(1/H(q))

for all sufficiently large N, with a positive constant. Proof: the prefix estimate from section 1 implies s_N/N>=alpha-o(1). If M_N>=N^2 the asserted bound already holds (H(q)>1/2 in this interval). Otherwise choose L=floor(log_2 M_N), so L=O(log N) and L tends to infinity by distinctness. Sum the odd counts in the N-L+1 sliding parity windows of length L. The sum is at least L*s_N-L*(L-1), since only boundary inputs lose multiplicity. Thus their average fraction of odd inputs is at least alpha-o(1). A positive fraction of these windows must have at least q*L odd inputs: for example for all sufficiently large N the fraction is at least (alpha-q)/(2*(1-q)).

Each parity word of length L corresponds to exactly one residue modulo 2^L (induction by lifting either r or r+2^L). The number with at least q*L odds is at most 2^(L H(q)), by the standard binomial exponential-moment bound: sum over such words of q^s (1-q)^(L-s) is at most 1, and each summand is at least q^(qL)(1-q)^((1-q)L). Each residue has at most two representatives in [1,M_N] since 2^L<=M_N<2^(L+1). The starting values of the windows are distinct, so the number of high-odd windows is at most 2*2^(L H(q))<=2*M_N^H(q). Comparing the lower and upper counts proves the estimate.

Taking q upward to alpha yields

    liminf log(M_N)/log(N) >= 1/H(alpha) = 1.0526808586... .

By section 1, M_N <= n*(N+1)^(1/6)*max_{j<=N} P_j. Therefore

    liminf log(max_{j<=N} P_j)/log(N) >= 1/H(alpha)-1/6
                                              = 0.8860141919... .

These are necessary growth conditions for an arbitrary nonperiodic positive orbit. They rule out bounded or sufficiently slowly growing prefix multipliers, and in particular any hypothetical divergent orbit having M_N=O(N^(1.05)). They do NOT rule out faster growth or all aperiodic parity words. The exponent is a derived bound here; research priority is not asserted. The elementary entropy bound concerns the number of residue classes, not independence of an orbit's parities.

The program checks a finite integer version: with W=N-L+1, threshold k, and odd count s, the number h of windows containing at least k odds satisfies

    h >= max(0, ceil((L*s-L*(L-1)-W*(k-1))/(L-k+1))),
    h <= ceil(M_N/2^L) * sum_{j=k}^L binom(L,j).

A lower bound on s is found by exact integer comparison using section 1 and x_N>=1. Failure of the inequality excludes a hypothetical growth envelope. Passing is only a necessary condition. The sample million-step linear envelope in the audit passes this particular finite test; it is not evidence for an actual orbit.

## 3. Positive cycles: a finite rational certificate

Suppose a nontrivial positive cycle has minimum M or greater, period p, and o odd inputs (o>0). Let e=p-o be the number of even inputs. Multiplying each step ratio around the cycle gives

    (p/o) log(2)-log(3) = (1/o) sum_{odd x in cycle} log(1+1/(3x)) > 0.

At most e odd inputs are immediately preceded by even inputs. All other odd inputs have a preceding odd input and are >=(3M+1)/2. Applying log(1+t)<t gives

    p*log(2)-o*log(3) < (2o+e)/(9M) = (p+o)/(9M).

Hence

    log(3)/log(2) < p/o < (log(3)+1/(9M))/(log(2)-1/(9M)).

The logs are rigorously bounded using 100 rational terms of log(x)=2 sum_{j>=0} t^(2j+1)/(2j+1), t=(x-1)/(x+1), with a geometric upper bound on the remaining tail. There are no floating-point decisions. Stern-Brocot search finds adjacent fractions a/b<c/d with bc-ad=1 surrounding this whole outer rational interval. Their mediant (a+c)/(b+d) lies inside the interval. Every fraction strictly between the neighbors has numerator >=a+c and denominator >=b+d: for p/o inside, bp-ao and co-dp are positive integers and reconstruct p,o as positive integer combinations of the two neighbor vectors. The independent certificate checker validates the determinant, enclosure and mediant, without rerunning the search. This is a conservative continued-fraction-style exclusion, not a world record or a proof that the mediant describes a genuine cycle.

Fresh local verification of all n through 1,000,000 gives M>=1,000,001 for a nontrivial cycle. The certified lower bounds are 2,966 odd steps and 4,701 total shortcut steps. Using the published Bařina verification of all positive seeds below 2^71 (2025), the exact certificate gives at least 72,057,431,991 odd steps and 114,208,327,604 total shortcut steps. The adjacent rational witnesses are 103768467013/65470613321 and 10439860591/6586818670. The latter large bound relies on the external published computation; this local experiment does not replicate it. It excludes all shorter positive cycles, not all cycles. Stronger bounds may already be known.

Additionally, exhaustive parity-word enumeration through length 18 uses the exact candidate n=B/(2^p-3^o) for a word with affine map (3^o*n+B)/2^p. Every positive integer candidate is simulated directly; only the cycle members 1 and 2 occur. This separate computation is a control, not the method establishing the large cycle bound.

## 4. Reproduction

Place this Python file alongside CornfieldLabs_Ramanujan_Protocol.py. The recorded run performed:

- 999,999 first-descent verifications through 1,000,000 (largest first-descent time 176 at seed 626331).
- 524,286 parity-word cycle examinations through length 18 and 8,190 independent affine-sum checks.
- 8,190 parity-residue checks; 90 binomial-tail checks.
- 10,000 product/odd-count tests and 56,410 finite-window tests.
- 4,096 balanced-word prefix checks; eight malformed Farey certificates rejected; altered ledger rejected.
- Separate deterministic replay passed. Local first run 10.446 seconds.

```
python CornfieldLabs_Collatz_Arithmetic_Rigidity.py audit --out NEW_RECORD.json
python CornfieldLabs_Collatz_Arithmetic_Rigidity.py cycle 2361183241434822606848
python CornfieldLabs_Collatz_Arithmetic_Rigidity.py verify COLLATZ_RIGIDITY_EVIDENCE.json --pin 4a1a627bd44f1828f9204b056aeee9f616f10e182fdaae6a569629b9aa16b94f
```

The cycle subcommand takes a hypothesized lower bound on the cycle minimum; the output is valid only for cycles satisfying that hypothesis. Resource limits on finite audits are not assumptions in the mathematical theorems. The two universal obligations remain: exclude all nonperiodic positive orbits with faster growth, and exclude the remaining positive cycle lengths. No new proof of Collatz is claimed.

Reference: D. Bařina, Improved verification limit for the convergence of the Collatz conjecture, Journal of Supercomputing (2025), DOI 10.1007/s11227-025-07337-0. Classical parity coding, affine cycle equations and continued-fraction cycle bounds are not claimed as new.
"""

# ========================================================================
# README_COLLATZ_ARITHMETIC_TRANSPORT.md
FILES['README_COLLATZ_ARITHMETIC_TRANSPORT.md'] = r"""# CornfieldLabs Collatz Omega Z — Arithmetic Transport

Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

**Proof status: OPEN.** This extension establishes an exact sparse ternary endpoint theorem, a common singularity obstruction for both kinds of counterexample, and a period-unrestricted exclusion of cycles contained within one multiplicative octave. It does not prove that the exceptional ternary set is avoided by positive integer orbits. No claim of publication priority is made.

## 1. Exact arithmetic transport

Use the accelerated odd Collatz map U(x)=(3x+1)/2^a(x), with a(x)=v2(3x+1). For a positive valuation word w=(a_0,...,a_{R-1}), put S=sum a_i and S_j=sum_{i<j} a_i. Define

    B(w)=sum_{j=0}^{R-1} 3^(R-1-j) 2^S_j.
    2^S U^R(x)=3^R x+B(w).

The finite word determines one starting odd residue class modulo 2^(S+1) and one endpoint odd residue class modulo 2*3^R (Lambda cylinder). Its endpoint residue modulo 3^R is

    b(w)=B(w)*2^(-S) mod 3^R
        = sum_{i=1}^R 3^(i-1) 2^(-a_{R-1}-...-a_{R-i}) mod 3^R.

In particular b(w) is a unit. This is the same arithmetic offset family underlying the Syracuse random variable in Terence Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum of Mathematics, Pi 10 (2022), e12, https://doi.org/10.1017/fmp.2022.8. Tao's theorem is an almost-all result in logarithmic density, not a theorem about every trajectory. Our counting argument does not assume the random valuation law or uniform orbit residues.

**Exact inverse criterion.** For a positive odd y, there exists a positive odd x with U^R(x)=y and valuation word w if and only if y=b(w) mod 3^R. Necessity follows from the affine identity. For sufficiency, the congruence gives 3^R | 2^S y-B. Write B=3 B_prev+2^S_prev. Modulo 3 we obtain 3 | 2^a_last y-1. The resulting z=(2^a_last y-1)/3 is a positive odd integer (positive numerator, odd quotient), with exact forward valuation a_last since 3z+1=2^a_last y and y is odd. It satisfies 3^(R-1) | 2^S_prev z-B_prev. Induction completes the reverse traversal. Thus the ternary condition is necessary and sufficient for a prescribed finite inverse path, not merely a numerical heuristic.

## 2. Sparse endpoint sets

For 1<beta<2 and R>=1, define t=floor(beta R) and A_R(beta) as the set of 3-adic integers whose residue modulo 3^R equals b(w) for some R-word w with S<=t. The number of positive compositions of s into R parts is C(s-1,R-1). Summing gives

    |A_R mod 3^R| <= sum_{s=R}^t C(s-1,R-1) = C(t,R).

Let lambda be normalized Haar measure on Z_3, so lambda(A_R)<=C(t,R)/3^R. Normalized Haar on the units assigns at most (3/2) times that value. Collisions can make the actual support smaller. With h(beta)=beta log2(beta)-(beta-1)log2(beta-1),

    C(t,R) <= 2^(R h(beta)).

Proof: in the binomial expansion (p+(1-p))^t, take p=1/beta. The single binomial term is at most 1, giving C(t,R)<=beta^t/(beta-1)^(t-R). This last expression is increasing in t and t<=beta R. If h(beta)<log2(3), the Haar measures are summable and E_beta=limsup_R A_R(beta) has Haar measure zero by the first Borel-Cantelli lemma. No probabilistic independence is required. For rational beta=b/c, the strict entropy inequality is certified by b^b < 3^c c^c (b-c)^(b-c). The code checks this for 8/5, 13/8 and 41/25, with exact integer arithmetic.

## 3. A common necessary condition for divergent or cyclic counterexamples

The audit verifies first descent for every odd 3<=n<32768. Strong induction gives convergence of every integer below 32768 (even numbers reduce by halving). If a trajectory never reaches 1, all its odd states must therefore be >=M=32768, since any smaller state converges. This includes both any orbit of a nontrivial cycle and every hypothetical divergent orbit. The exact inequality

    (3M+1)^200 < 2^317 M^200

implies log2(3+1/M)<beta0=317/200. The logarithmic telescope along N odd steps is

    S_N = sum_{i<N} log2(3+1/x_i) + log2(x_0/x_N).

Since x_N>=1, limsup S_N/N <= beta0. For a genuinely divergent orbit one can use the stronger bound log2(3), because x_i tends to infinity. For a cycle, the mean over one complete period is itself strictly below beta0. No assumption of random parities enters this argument.

Fix R, and examine the N-R+1 sliding valuation blocks from the first N odd steps. Their total valuation sum is <=R S_N, because all valuations are positive and each appears at most R times. Hence their limiting upper mean is <=beta0 R. For the fraction f of blocks having sum <=t, every low-sum block has sum >=R and every other block has sum >=t+1. Therefore

    mean >= f R + (1-f)(t+1),
    f >= ((t+1)-mean)/(t+1-R).

Let mu be any subsequential weak limit on the compact space Z_3 of the empirical orbit measures (1/N) sum_{i<N} delta_{x_i}. Removing R initial/final endpoints does not affect any fixed R limit. Each low-sum block ends in A_R(beta), which is clopen. Thus

    mu(A_R(beta)) >= (t+1-beta0 R)/(t+1-R).

By reverse Fatou for bounded indicators,

    mu(E_beta) >= limsup_R mu(A_R(beta)) >= (beta-beta0)/(beta-1).

For beta=41/25 this is 11/128=0.0859375. E_beta has zero Haar measure. Therefore every empirical weak limit of any hypothetical counterexample has a singular component of mass at least 11/128. For a nontrivial cycle, taking R through multiples of its odd period shows all its cycle states lie in E_beta (mass 1). This is an exact arithmetic obstruction, common to both cases. It does not show E_beta excludes positive integers or orbit limits. Haar-null is not empty, and a positive integer sequence can converge to a nonpositive or noninteger 3-adic point. Even the trivial orbit at 1 has an atomic empirical measure. A proof by absolute continuity would require a theorem specifically concerning orbits avoiding 1; this is not supplied here.

For R=4096, beta=13/8, the exact cardinality bound gives Haar density <=5.01989963e-31, while any hypothetical counterexample's empirical weak limit must give A_R mass >=0.064365482. For beta=41/25, the corresponding bounds are 6.58890754e-6 and 0.086132723. These are bounds on limiting empirical measures at fixed R, not observed infinite trajectories and not probabilities that Collatz is false. The exact fractions are in the evidence file.

## 4. A period-unrestricted cycle exclusion by octave geometry

**Theorem.** If a primitive positive integer cycle of U has k>1 odd states with minimum m and maximum M_c, then M_c >=2m+1. More generally, for a primitive positive rational affine cycle with minimum >=1 and maximum <2 times the minimum, the reduced common denominator equals D=2^S-3^k>1. Here a rational affine cycle means positive rational states obeying the prescribed equations 2^a_i x_(i+1)=3x_i+1 with positive integer a_i; it is not an integer Collatz cycle unless the states are positive odd integers.

Proof. Assume the cycle is within [m,2m), m>=1. All a_i belong to {1,2}, because a_i>=3 would give a next value <(6m+1)/8<m. The condition of staying in the octave forces the branch a=2 exactly when 3x+1>=4m; a=1 otherwise. Order the k distinct states increasingly and let h be the number on the a=2 branch. Both branches occur: all a=1 has no positive cycle, and all a=2 has only the fixed point 1. Each branch is strictly increasing, and every a=2 image precedes every a=1 image (upper bound (6m+1)/4 versus lower bound (3m+1)/2). Because the map is a permutation of the states, rank i is sent to i+h mod k. Primitivity gives gcd(h,k)=1. In terms of ranks, the valuation at i is 1+1[i+h>=k]. Hence the words starting from ranks 0 and 1 have carries

    a_r(j)=1+floor((r+(j+1)h)/k)-floor((r+jh)/k).

The difference of the two floor terms at time j is 1 exactly when jh=k-1 mod k. There is one such j in 1,...,k-1, and no such j at 0 or k. The two valuation words therefore differ only by an adjacent swap of 1 and 2. In the affine numerator formula, swapping these adjacent valuations alters exactly one partial sum S_j, changing the numerator by +/- 3^u 2^v (2-1) for nonnegative u,v. Since each rotated numerator B_i satisfies 2^a_i B_(i+1)=3B_i+D and gcd(D,6)=1, the common gcd gcd(D,B_i) is the same for every rotation. It divides the numerator difference, which has no prime factors outside {2,3}. Therefore gcd(D,B_i)=1. In a positive cycle D>0 by the fixed-point equation; S>=k+1>=3, and D=2^S-3^k is 5 or 7 mod 8, not 1. Its reduced denominator is consequently D>1. Integer cycles in an octave are impossible. Since positive odd integer states cannot equal 2m, M_c>=2m+1. QED.

This result excludes a special class at every period length, not all cycles. The audit examines all 8,188 binary valuation words of lengths 2 through 12 and finds 147 primitive positive rational cycles satisfying the octave hypothesis (oriented words, not distinct cycles). For each it checks exact rank rotation, adjacent swap, and reduced denominator. No claim of a new global cycle-length record.

## 5. Why a fixed-modulus proof attempt fails

An expanding periodic word w, S< R log2(3), has a negative rational fixed point B/(2^S-3^R) whose denominator is coprime to 6. For any even mixed modulus m0=2^a 3^b (a>=1), and any finite number l of repetitions, choose a positive odd n congruent to this rational fixed point modulo m0*2^(l S). At every prescribed step the difference between the lifted integer state and the rational state is divisible by m0 after accounting for the cumulative divisions by 2. The rational states are 2-adically odd by the affine equations, and the positive lift has the same exact valuations. Consequently it follows the same residue trace throughout the prescribed finite horizon. Its value strictly expands after each block, since 3^R>2^S and B>0. This is a rigorous counterexample to a uniform finite-time mixing/descent claim based only on fixed residue resolution. It is not a positive infinite expanding orbit. The audit verifies 60 such lifts with 4,380 operations, including -1 and -5 rational/integer fixed points of expanding word patterns.

## 6. Agent GI and proof status

This extension actually imports the recovered original `agent_gi_conjecture_generator.py` (including its GI 13 extension). It verifies four native reports: the elementary algebraic transport expansion, a real polynomial nonnegativity subproblem, a finite logical countermodel showing that BadOrbit -> SingularLimit alone does not entail not BadOrbit, and a tableau showing conditional closure if not SingularLimit is added. Here SingularLimit abbreviates a nonzero exceptional-set mass. The countermodel interprets abstract propositions, not Collatz arithmetic. The tableau does not prove its added premise. Four recomputed-hash verdict forgeries are rejected. GI is not a complete number-theoretic theorem prover and has not certified universal Collatz convergence.

The exact remaining obligation is to exclude positive mass on E_beta in the empirical limits of every actual orbit avoiding 1, or obtain another independent contradiction. The singularity theorem is only a necessary condition; proving the needed avoidance would complete both cases. A fixed finite modular obstruction cannot supply it. No unsupported premise was promoted to a theorem.

## 7. Reproduce

Keep these files beside the existing `CornfieldLabs_Ramanujan_Protocol.py`, `CornfieldLabs_Collatz_Spectral_Carry_Closure.py`, and the original `agent_gi_conjecture_generator.py`. All three are included unchanged in the optional source bundle. Standard library only. Use a new evidence filename when running again.

```
python CornfieldLabs_Collatz_Arithmetic_Transport.py audit --out my_z_evidence.json
python CornfieldLabs_Collatz_Arithmetic_Transport.py verify COLLATZ_Z_EVIDENCE.json --pin 206a56d8a8c1e95022b7c38277d176d78800ae17ea2581c1572b83438495bd64
```

Replay recomputes the deterministic audit, including native GI reports, and checks the Ramanujan chain and source fingerprints. Finite tests are not universal proofs. The run took 3.132 seconds, replay 2.879 seconds on the local runtime; neither is a hardware-independent benchmark. No earlier source file was modified. The first draft audit was rerun after adding the octave theorem and is excluded from final totals. The final evidence includes 39 exact cardinality bounds, 94,002 enumerated low-sum words, 451,660 actual low-sum endpoint checks, and all other counts in the results file. Counts overlap across controls and are not distinct independent mathematical problems.
"""

# ========================================================================
# README_COLLATZ_BINARY_EXTINCTION.md
FILES['README_COLLATZ_BINARY_EXTINCTION.md'] = r"""# CornfieldLabs Collatz Omega Theta
## Binary Extinction and Cyclic Rigidity

Additive extension to Spectral Carry Closure (Lambda) and the Ramanujan Protocol. No existing source file is modified. This document proves two restricted exclusion theorems at arbitrary depths and periods. It does not establish Collatz, or claim priority for related complexity and cyclic-transposition arguments.

### 1. Exact odd-map coordinates

For positive odd x, define U(x)=(3x+1)/2^a, where a=v2(3x+1). For a valuation word w=(a_0,...,a_(L-1)), let S=sum(w) and

    B(w) = sum_(h=0)^(L-1) 3^(L-1-h) 2^(a_0+...+a_(h-1)).

The exact transport is 2^S U^L(x)=3^L x+B(w). Lambda establishes that the starts realizing w form a single odd residue class modulo 2^(S+1), and their endpoints form a single class modulo 2*3^L. We use this on overlapping and nonadjacent windows, not just adjacent repeated words.

### 2. Two-sided collision theorem

Let x_i and x_j, i<j, be odd states of a trajectory. Suppose their L preceding valuations agree (i>=L) and their R following valuations agree. Let S_f be the sum of the R following valuations. The equal past words imply x_j-x_i is divisible by 2*3^L, by affine transport from their congruent starting values. The equal future words imply divisibility by 2^(S_f+1). Since 2 and 3 are coprime,

    Q = 2^(S_f+1) 3^L divides x_j-x_i.

If the states differ, their separation is at least Q. Also U(x)+1 <= 3(x+1)/2 for every positive odd x, so x_h+1 <= (n+1)(3/2)^h for the initial odd n. Consequently, for distinct matching states,

    n+1 > Q (2/3)^j,
    n >= floor(Q 2^j / 3^j).

This is a computable necessary condition on the initial integer. If the inequality fails, the states must coincide; determinism forces an eventually periodic trajectory. If a recorded valuation continuation disagrees after the equal windows, coincidence is impossible, so the lower bound applies even without an infinite aperiodicity assumption. These conclusions hold for overlapping windows too. The code checks this bound with exact integers.

### 3. Universal factor-complexity constraint for aperiodic positive trajectories

Let p(R) be the number of distinct length-R valuation factors of an infinite trajectory, possibly infinity. If the trajectory is not eventually periodic, all its odd values are distinct. When p(R) is finite, the first p(R)+1 starting positions contain two identical length-R words, at indices i<j<=p(R). Since each valuation is at least 1, the preceding theorem with L=0 yields

    2^(R+1) < (n+1)(3/2)^p(R).

Thus

    p(R) > (R+1-log2(n+1))/log2(3/2),
    liminf p(R)/R >= 1/log2(3/2) = 1.709511291... .

The infinite-complexity case is interpreted in the extended real sense and satisfies the same lower bound. In particular, no positive nonperiodic Collatz orbit has a Sturmian valuation word (p(R)=R+1). This rules out even formal expanding words of minimal aperiodic factor complexity. Similar complexity arguments occur in public Collatz investigations; no novelty or priority is asserted.

### 4. Sharpening with average valuation

Suppose a nonperiodic positive orbit has a finite limiting mean valuation alpha = lim S_j/j. Distinctness and positivity imply x_j tends to infinity: each bounded set of integers can be visited only finitely often. Hence

    log2 x_j = log2 n + j log2(3) - S_j
               + sum_(h<j) log2(1+1/(3x_h)),
    log2 x_j = lambda j + o(j), lambda=log2(3)-alpha.

The correction is o(j) by Cesaro averaging. Necessarily lambda>=0. If p(R)/R is bounded along a subsequence, choose a repeated factor with i<j<=p(R)=O(R). The convergence S_h=alpha h+o(h) gives, uniformly for all indices h=O(R), error o(R) (split finitely many small indices from the remainder). Its common valuation sum is therefore alpha R+o(R). The congruence gives

    alpha R + o(R) <= log2 |x_j-x_i| <= lambda p(R)+o(R).

If alpha<log2(3), it follows that

    liminf p(R)/R >= alpha/(log2(3)-alpha).

If alpha=log2(3), the assumption of a bounded subsequence is contradictory, and p(R)/R tends to infinity. If alpha>log2(3), positivity is already contradicted by log2 x_j=lambda j+o(j). These are necessary conditions, not sufficient tests for a positive trajectory. An arbitrary word need not have a limiting mean or low complexity.

### 5. Example: Fibonacci valuation extinction

The substitution 1 -> 12, 2 -> 1 generates an infinite aperiodic Sturmian word, with frequency of 2 equal to 1/phi^2. Hence its mean valuation is 1+1/phi^2=1.381966..., strictly below log2(3). Its affine coefficient grows exponentially, and every finite prefix is realized by an infinite arithmetic progression of positive odd starts. But p(R)=R+1 contradicts Section 3, so the infinite word cannot be realized by a positive integer. By Lambda's zero-tail criterion, its mixed-radix extension digits are necessarily nonzero infinitely often. This proves an infinite-word exclusion without needing the repeated block to occur adjacently. The audit also constructs explicit finite prefixes for which distinguishing continuations force distinct states, yielding seed-size lower bounds in exact integer arithmetic.

### 6. Cycle transposition obstruction

A positive cycle of k odd operations with word w has D=2^S-3^k>0 and D divides B(w). Every rotation of w also represents a positive integer cycle state, so D divides every corresponding numerator. Suppose two rotations w,z differ by just one adjacent transposition of a,b at positions i,i+1. Their internal prefix sums differ at only one index. If h=sum(w[:i]), the exact difference is

    |B(w)-B(z)| = 3^(k-2-i) 2^(h+min(a,b)) (2^|a-b|-1).

The integer D is odd and coprime to 3, and so D divides 2^|a-b|-1. In particular if |a-b| is 1 or 2 then D must equal 1 (the gap-two factor is 3). But 2^S-3^k=1 has no solution for k>=2 and S>=k: for even k, 2^S would be 2 modulo 8, impossible with S>=2; for odd k>=3, it would be 4 modulo 8, impossible with S>=3. Thus every cycle word admitting such a pair of rotations is excluded for k>=2. This also covers words which are not balanced. No search cutoff occurs in this theorem.

### 7. All cyclically balanced positive cycles are trivial

Define a cyclic valuation word as balanced if the sums over any two cyclic windows of the same length differ by at most one. Their mean sum at length l is l*S/k; hence every such sum equals floor(l*S/k) or ceil(l*S/k). Rotate the word to begin at an index where the periodic discrepancy S_i-i*S/k is maximal. All prefix sums of this rotation are <= l*S/k, hence they equal floor(l*S/k). The word is mechanical:

    w_i = floor((i+1)S/k)-floor(iS/k).

If gcd(S,k)=g>1, this word is a repetition of the reduced mechanical block of length k/g. A genuine positive cycle with repeated valuation block has a fixed point for that block: its affine map has positive slope 3^(k/g)/2^(S/g), and a strictly increasing affine map cannot have a periodic point that is not fixed. Reduce to the primitive block. If k=1, its positive integer fixed point satisfies (2^S-3)x=1, giving x=1 and S=2.

If k>=2 and gcd(S,k)=1, consider intercepts 0 and 1/k, with respective increments

    floor(((i+1)S+t)/k)-floor((iS+t)/k), t=0,1.

The second word is a cyclic rotation of the first: rotate by the modular inverse of S modulo k. Exactly one internal prefix sum increases by one, since exactly one i in 1,...,k-1 has i*S congruent to k-1 modulo k. The two words consequently differ by an adjacent swap of consecutive valuations. Section 6 excludes closure. Therefore no nontrivial positive Collatz cycle can have a cyclically balanced valuation word, at any period. This is a restricted cycle exclusion, not an assertion that all positive cycle words must be balanced. Related single-transposition and balanced-word exclusions appear in existing work.

### 8. Audit and replay

Place this file beside the Ramanujan Protocol and Spectral Carry Closure Python files. Standard library only.

```sh
python CornfieldLabs_Collatz_Binary_Extinction.py audit --out COLLATZ_THETA_EVIDENCE.json
python CornfieldLabs_Collatz_Binary_Extinction.py verify COLLATZ_THETA_EVIDENCE.json --pin 9529388ab1a8eac3216355600f3cb732f90bdfb5bfa072f624f76b553976ea2f
```

The actual deterministic run checked 2,048 joint-window congruences and 2,048 independent cylinders, 60,068 distinct and 84,022 coincident repeated windows on 256 seeded 48-bit odd trajectories, 9 Fibonacci finite extinction bounds, 5,021 primitive mechanical certificates (2,083 had positive denominators), 8,190 two-symbol cyclic words through period 12 (474 balanced, including 12 copies of the trivial word), and 260 positive-denominator words admitting the general adjacent-swap exclusion. Counts overlap; they are checks, not independent discoveries or new global cycle bounds. Initial execution took about 1.08 s and replay 1.06 s locally. An altered ledger was rejected. Source functions from Lambda are reused and compared with an independent direct numerator sum. The Ramanujan hash chain binds the deterministic summary to a separately retained pin; this is not a signature or timestamp. The original scripts were inspected and left unchanged. Agent GI was not invoked, and no live GitHub repository was tested.

### 9. Remaining obligation

High-complexity aperiodic valuation words are not excluded, and nontrivial cycles with unbalanced valuations outside the transposition obstruction are not excluded. A universal upper bound contradicting the necessary complexity inequality, or a universal cycle-balance theorem, would require additional proof. In fact local valuation cylinders permit arbitrary finite words, so finite tests alone cannot supply either. Universal Collatz remains OPEN independently of peer review.

### Related reading

* Tao, Almost all orbits of the Collatz map attain almost bounded values, https://arxiv.org/abs/1909.03562 (valuation transport and distribution background).
* Berstel, The origins of combinatorics on words, https://igm.univ-mlv.fr/~berstel/Articles/2007Origins.pdf (Fibonacci word and Sturmian complexity).
* Public Collatz research discussion, A subspace criterion and factor-complexity barrier for Collatz parity words, https://rstation.ai/r/collatz/posts/6 (related complexity barrier; not relied on for proofs above).
* Closed-Form Rearrangement Brackets, Dual Simplex Extrema, Stern–Brocot Parent Determinants, and Single-Transposition Exclusions for Collatz Cycles, https://rstation.ai/problems/collatz/papers/4 (related transposition approach; not relied on for proofs above).
"""

# ========================================================================
# README_COLLATZ_COLLECTIVE_CONVERGENCE.md
FILES['README_COLLATZ_COLLECTIVE_CONVERGENCE.md'] = r"""# CornfieldLabs Collatz Omega — Collective Convergence

Research extension of the Ramanujan Protocol. **Universal Collatz convergence remains open.** This is a standalone standard-library experiment; it does not invoke the existing Agent GI or SAT engines or modify previous files.

## Map and exact joining certificate

Use the shortcut map T(n)=n/2 for even n, (3n+1)/2 for odd n. A certificate (n,m,j,k) with 1<=m<n and T^j(n)=T^k(m) is sufficient for convergence of n if all smaller positive integers converge. Existence of such a certificate for every n>1 is equivalent to Collatz by strong induction. The checker runs both forward trajectories, independently of the inverse search.

The inverse branches are E(x)=2x and O(x)=(2x-1)/3, the latter allowed exactly for x=2 mod 3. The inverse word EOO gives a whole descending class: if n=4 mod 9 and n>=4, m=(8n-5)/9 is positive, m<n, and T^3(m)=n.

## Fixed-horizon obstruction (exact proof)

For arbitrary positive J,K choose n>1 by the Chinese remainder theorem satisfying n=-1 mod 2^J and n=0 mod 3^K. Write v=v_3(n). For j<=J, all first j forward steps are odd and x=T^j(n)=(3/2)^j n+(3/2)^j-1.

Any inverse word from x with at most v+j odd inverse branches can be evaluated symbolically as a*n+y, starting with a=(3/2)^j and y=a-1. The even inverse updates (a,y) to (2a,2y); the odd inverse updates to (2a/3,(2y-1)/3). Before the (b+1)-th odd inverse, the 3-adic valuation of a*n is v+j-b >=1, so the validity congruence on the actual integer implies y=2 mod 3 in the dyadic rationals. Thus the odd update preserves a dyadic rational intercept. The denominator of y divides 2^max(j-l,0) after l inverse steps.

For l<=j, monotonicity of the branches and E(y)>=O(y) for y>=0 imply y>=(3/2)^(j-l)-1>=0. At l=j the intercept is a nonnegative integer. Thereafter legal inverse branches preserve nonnegative integers. At all stages a>=y+1: odd updates scale both a and y+1 by 2/3, while even updates double a and replace y+1 by 2(y+1)-1. Consequently a>=1 and a*n+y>=n. No such inverse word supplies a smaller integer. In particular, there is no certificate with j<=J and k<=K for the CRT starting integer. This is an obstruction to fixed search horizons, not a counterexample to Collatz; it does not exclude certificates at unbounded depth.

## Actual finite experiment

For n=2..100000, forward horizon 12, inverse horizon 8:

- Forward descent: 94,480 starts.
- Forward or a single odd inverse bridge: 96,870 starts.
- Collective joining: 98,052 starts; 1,182 additional witnesses.
- Unresolved at these horizons: 1,947 starts.
- All 98,052 witnesses passed forward replay.
- All 11,111 positive EOO family members in the range checked.
- 24 CRT barrier controls; 17,116 symbolic-state invariant controls.

Breadth-first inverse search was compared against a separate recursive minimum-ancestor evaluator for starts not settled by the earlier routes. These are bounded tests, not proof of universal convergence. This extension is inspired by the earlier evidence workflow but does not import the original Ramanujan ledger machinery. Its evidence digest is a reproducibility pin, not a signature. No claim of mathematical publication priority or a polynomial-time bound is made.

## Reproduce

```sh
python CornfieldLabs_Collatz_Collective_Convergence.py --out COLLATZ_COLLECTIVE_EVIDENCE.json
python CornfieldLabs_Collatz_Collective_Convergence.py --verify COLLATZ_COLLECTIVE_EVIDENCE.json --pin c944de36c670770122ee2775173456cd4b51bc8ba7537308cb66788f3432c20e
```

The first command refuses to overwrite existing evidence. Use another output name for a new run. The second checks the independently retained digest, source digest, and reruns the experiment (timings excluded from comparison). The recorded run took 2.1647 seconds on the test host; timings and memory vary.
"""

# ========================================================================
# README_COLLATZ_COMPLEXITY_CONTRACTION.md
FILES['README_COLLATZ_COMPLEXITY_CONTRACTION.md'] = r"""# CornfieldLabs Collatz Omega Psi
## Complexity-Induced Contraction | Residue Defect and Local Cycle Rigidity

An additive research extension of Lambda (Spectral Carry Closure), Theta (Binary Extinction), and the Ramanujan evidence chain. All original files remain unchanged. Universal Collatz is **OPEN**. No claim of priority for classical valuation cylinders, entropy inequalities or cyclic affine formulas. Standard-library Python. The name describes the research question, not a theorem that complexity alone induces contraction.

### 1. An exact common obstruction to both counterexample types

Write U(x)=(3x+1)/2^a for positive odd x, a=v2(3x+1). Let x_i=U^i(n), a_i=v2(3x_i+1), and c_i=min(a_i,4). Set C_k=sum_{i<k} c_i. For n>=33, suppose no odd iterate among x_1,...,x_k is below n. Then each input to the first k operations is >=n, and

    x_k/n = product_{i<k} (3+1/x_i)/2^a_i
          <= (100/33)^k / 2^C_k.

The integer inequality 100^5 < 256*33^5 proves (100/33)^5<2^8. Thus 5*C_k>=8*k would give x_k<n, a contradiction. Therefore a positive odd seed n>=33 with no descent through k must satisfy

    5*C_k < 8*k.

Equivalently, 5*C_k>=8*k certifies that at least one of those k iterates is below n. This is a sufficient condition, not necessary. The checker verifies the submitted valuation word on the actual seed. No statistical hypothesis is involved.

The clipped valuation is a function of the odd residue modulo 16:

    c(x)=1 + 1[x=1 mod 4] + 1[x=5 mod 8] + 1[x=5 mod 16].

Among uniform odd residues the four values of c have probabilities Q=(1/2,1/4,1/8,1/8), with mean 15/8. For any empirical distribution P on these four bins, expectation of c differs from that of Q by at most 3*TV(P,Q), where TV=(1/2)*sum |P_j-Q_j|. This follows by assigning at most the range 3 to the total positive mass difference. The non-descent bound consequently gives

    TV(P,Q) > (15/8 - 8/5)/3 = 11/120.

Total variation distance of the original distribution on the eight odd residues modulo 16 from the uniform distribution is at least this large, since grouping residues cannot increase TV. Also at least one of the three observed nested congruence frequencies must be below its uniform frequency by more than 11/120 (their three deficits sum to more than 11/40). A least counterexample must have this defect for every nonempty prefix. The audit checks descent for every integer 2 through 32, so a least counterexample would be odd and >=33. No proof beyond this necessary condition is implied.

### 2. Aperiodic trajectories and all positive cycles

For a non-eventually-periodic positive odd orbit, all states are distinct and x_i tends to infinity. The exact identity

    log2 x_N = log2 n + N log2 3 - S_N
               + sum_{i<N} log2(1+1/(3x_i)), S_N=sum a_i,

has a correction o(N), by Cesaro averaging. Since log2 x_N>=0, limsup S_N/N <= log2 3. As C_N<=S_N, every such orbit satisfies

    liminf TV(P_N,Q) >= (15/8-log2 3)/3 = 0.0966791664... .

This does not assume a limiting empirical distribution or random parity. In particular, any nonperiodic positive orbit whose odd residues are asymptotically uniform modulo 16 is impossible. This rules out residue-normal divergence, not arbitrary divergence.

For a nontrivial positive cycle, take n to be its minimum odd member. It cannot have a member <=32 by the verified finite descent controls, and it cannot contain 1. All states are >=33. The same argument applies to one full period, whose endpoint is n, giving TV(P_cycle,Q)>11/120. Thus residue-normal cycles, and indeed cycles with smaller residue defect, are excluded at every period length. The minimum bound uses only the small local verification, not a world-record computational bound.

### 3. Relative entropy reserve at every fixed window length

Let Q_R be the product geometric distribution on positive integer valuation words of length R, Q_R(w)=2^(-sum(w)). This is the exact finite-cylinder reference distribution of uniformly sampled odd residues (in the limiting 2-adic sense), not an assertion about independence within an individual orbit. See Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum of Mathematics, Pi (2022), https://arxiv.org/abs/1909.03562, and Lambda.

For 1<b<2, let G_b(a)=(1/b)*(1-1/b)^(a-1), a>=1. For a finite empirical R-word law P, relative entropy in bits obeys

    D(P || Q_R) = D(P || G_b^R) + E_P[log2(G_b^R/Q_R)]
               >= R[-log2 b - log2(1-1/b)]
                  + E_P[sum(w)]*[1+log2(1-1/b)].

The last slope is negative. When the empirical mean valuation per symbol is at most b, the lower bound is R*I(b), where

    I(b) = b - log2 b + (b-1)*log2(1-1/b)
         = b*[1-H_2(1/b)].

For a nonperiodic positive orbit, let P_{N,R} count the R-letter windows at positions 0,...,N-1. Their total valuation sum is at most R*S_{N+R}; thus limsup E[sum(w)]<=R*log2 3 for each fixed R. Substituting b=log2 3 and taking liminf gives

    liminf D(P_{N,R} || Q_R)/R >= I(log2 3) = 0.07931861277... bits.

For a cycle with minimum >=33, the empirical law over all cyclic R-letter windows has mean valuation per symbol <8/5 (use the full, unclipped valuation in the same product estimate as section 1). Therefore D(P_R||Q_R)/R >= I(8/5)>0 at every fixed window length, including windows longer than the period. The entropy identity is a consequence of the nonnegativity of KL divergence; no assumption of independence is used. These are necessary information deficits, not an entropy upper bound that would finish Collatz. The audit tests the exact rational contraction and TV certificate; the KL formulas are analytic proofs, not floating-point acceptance criteria.

### 4. Challenge: exponential complexity is not a symbolic contraction law

Encode binary symbols by 0 -> (1,2), 1 -> (2,1). Start with three copies of (1,2). After each complete pair the total valuation is 3 and the multiplicative coefficient increases by 9/8. At an intermediate valuation, the factor is at least 3/4; after three initial pairs (9/8)^3*(3/4)>1, and the first three pairs themselves have expanding prefixes. Thus every prefix has coefficient >=1; after the initial empty prefix it is strictly >1. Every finite prefix belongs to a nonempty infinite positive odd residue cylinder. Since the affine intercept is nonnegative, every integer realizing that prefix stays above its starting value for the entire specified prefix.

At stage h, append the encoded versions of all 2^h binary strings of length h. The infinite valuation word has at least 2^h distinct factors of length 2h. Its average valuation tends to exactly 3/2 (every pair has sum 3), all equal-letter runs have length at most two, and the coefficient grows exponentially at complete pairs.

After each stage, inspect the cylinder's least representative r and endpoint y. Append a pair whose first valuation is different from v2(3y+1). There are always two choices of first valuation (1 or 2), so such a pair exists. In Lambda's extension formula, this forces a nonzero digit, since d=0 would mean r itself realizes the extended prefix. There are infinitely many stages. The least representatives increase without bound, so no finite positive integer realizes the complete infinite word.

This constructs an explicitly impossible formal infinite trajectory with exponential factor complexity, bounded single-symbol runs, an expanding coefficient and full finite-prefix realizability. It does not construct a divergent positive orbit. It challenges a proof strategy based on high factor complexity alone, including our own Psi proposal. The audit builds through stage 8, checks all 7,194 valuation steps with exact mixed-radix, independent affine and direct trajectory methods, and verifies the 256 aligned length-16 factors. The least positive integer realizing the constructed finite prefix has 10,792 bits. The infinite exclusion follows from the forced nonzero digits, not from the finite sample.

### 5. General cycle rigidity by local rearrangements

For a valuation word w of length k and total S, let B(w)=sum_{i=0}^{k-1} 3^(k-1-i)*2^(sum(w[:i])). The exact affine fixed-point condition is

    D=2^S-3^k>0, D divides B(w).

A positive cycle makes D divide B for every cyclic rotation. Suppose two rotations have the form p u q and p v q, where the shared prefix p and suffix q are arbitrary, u and v have the same length and the same total valuation. The affine concatenation identity B(ab)=3^len(b)*B(a)+2^sum(a)*B(b) yields

    B(p u q)-B(p v q) = 3^len(q)*2^sum(p)*(B(u)-B(v)).

D is coprime to 2 and 3. It must therefore divide the core difference, even after removing all powers of 2 and 3. For any collection of such nonzero normalized differences, D divides their gcd G. If D does not divide G, the proposed cycle is impossible. In particular G=1 excludes every D>1; for k>=2, D=1 is impossible by the modulo-eight argument in Theta. This generalizes the earlier adjacent-swap condition, including cores that involve three or more valuations and have no adjacent-swap witness. The proof holds for arbitrary core and cycle lengths. The implementation uses cores of at most five symbols for the finite audit.

Example w=(1,2,3). Here D=64-27=37. The three rotations have B values 23,53,49 (in order 123,231,312). The differences 49-23=26 and 53-49=4 normalize to 13 and 1, respectively. Their gcd is 1. There is no positive cycle with this word. This example has no single adjacent-swap witness. The audit checks the local identity by an independent direct numerator sum and compares with the full fixed-point divisibility test. Local obstructions do not establish that all cyclic words must have a small-core witness or a gcd of 1.

### 6. Reproduce the experiment

Keep the new Python source beside `CornfieldLabs_Collatz_Spectral_Carry_Closure.py` and `CornfieldLabs_Ramanujan_Protocol.py`. No other dependencies are required by this script. Run in a new output file (the audit refuses overwriting):

```sh
python CornfieldLabs_Collatz_Complexity_Contraction.py audit --out COLLATZ_PSI_NEW.json
python CornfieldLabs_Collatz_Complexity_Contraction.py verify COLLATZ_PSI_EVIDENCE.json --pin 3674bc9c85acac1eb61069291b607f9aa0576edb490fb1fcf2926155fcf4836f
```

The local deterministic audit and replay completed in 3.183 and 1.715 seconds. Recorded checks: 31 small-seed descents; 32,768 uniform-seed residue controls; 19,984 odd seeds with first descent and 49,191 preceding non-descent prefixes; 19,294 of those first-descent words met the sufficient clipped threshold; 512 seeded 128-bit segment controls; 7,194 formal word steps and eight forced digit extensions. The cycle audit enumerated 21,844 oriented words of length 1 through 7 over {1,2,3,4}; 451 have nonpositive denominator, 21,393 have positive denominator (including seven representations of the trivial cycle). The restricted adjacent-swap rule from Theta excluded 368, and the at-most-five-symbol local gcd rule excluded 16,634, including 16,266 additional words compared with that one rule. These counts are overlapping word-level checks, not distinct positive cycles or an improvement of the global cycle length record. All 49,878 local certificates agreed with direct arithmetic; 20 altered certificates and one altered evidence ledger were rejected. The full fixed-point checker found only the trivial fixed point in this finite enumeration. There were no incorrect results detected. Replay re-executes the deterministic audit; it is not an independent human proof review. The pin is a hash-chain integrity marker, not a timestamp or signature.

### 7. The remaining mathematical obligation

The unified residue-defect theorem says what every counterexample must do. It does not show that a positive integer orbit cannot sustain that defect. The complexity challenge explains why high formal complexity cannot itself supply such an impossibility. The cycle-local gcd theorem does not exclude all unbalanced words. Proving that every nontrivial positive orbit eventually accumulates enough clipped valuation to descend would suffice, but this is not established and is a potentially stronger statement than Collatz itself. Agent GI was not directly invoked. The earlier source files remain unchanged. The new theorem choices and finite audit limits are research decisions made here, not assumptions authorized by the user in a universal proof. Universal Collatz remains unresolved independently of peer review.
"""

# ========================================================================
# README_COLLATZ_CRITICAL_MASS_EXTINCTION.md
FILES['README_COLLATZ_CRITICAL_MASS_EXTINCTION.md'] = r"""# CornfieldLabs Collatz Omega XXI — Critical Mass Extinction

**Status: OPEN.** This module extends The Final Harvest without changing earlier source files. It proves an independent summable upper bound on a specified subset of finite-time survivors, not on the complete infinite survivor population. The complementary population remains unresolved.

## 1. Setup and closure criterion

Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. Write tau(n) for the first time at 1 (infinity if never), E={n:tau(n)=infinity}, I_j=[2^j,2^(j+1)) intersect N, and s=21/25. The fixed-target inverse population theorem of Krasikov and Lagarias (Acta Arithmetica 109 (2003), 237–258, https://arxiv.org/abs/math/0205002, https://websites.umich.edu/lagarias/doc/krasikov.pdf) implies E nonempty => sum_(n in E) n^(-s)=infinity. Indeed, any bad orbit contains a value prime to 3, and all its ancestors are bad. The inverse population is at least X^s for sufficiently large X, so partial summation gives logarithmic divergence. This published lower bound is an external input, not a result verified by Agent GI or this module.

For any finite schedule k_j, E intersect I_j is contained in {n in I_j:tau(n)>k_j}. Hence a summable upper bound on 2^(-sj) times the number of such finite-time survivors would prove Collatz. No fixed finite test establishes that infinite bound.

## 2. An independent summable upper bound on large early excursions

For each j>=1 set b_j=ceil(j/5) and

    A_j={n in I_j: max_(0<=t<=j) T^t(n) >= 3*2^(j+b_j)}.

**Theorem.** For every j>=1,

    |A_j| <= 2^(j-b_j),
    sum_(j>=1) sum_(n in A_j) n^(-21/25) <= 50.

Proof. If the first t shortcut operations contain o_t odd operations, define P_t=3^o_t/2^t. The exact affine formula has intercept B_t satisfying

    B_t/3^o_t = sum_(0<=i<t, x_i odd) 2^i/3^o_(i+1)
               <= (2^t-1)/3.

Consequently x_t <= P_t(n+(2^t-1)/3). For n in I_j and t<=j, the term in parentheses is strictly less than 3*2^j. Membership of A_j implies some P_t>=2^b_j.

The first j shortcut parity bits give a bijection between I_j and all length-j binary words. To see this, start with the empty word, and lift each parity cylinder modulo 2^t to its two classes modulo 2^(t+1). The two endpoints after t steps differ by 3^o_t, which is odd, so their next parities differ. This proves the bijection inductively.

On the finite parity tree assign weight 2^(-t) P_t to a node at depth t. Its two children have weights 1/4 and 3/4 of the parent's weight. Therefore every prefix-free collection of nodes has total weight at most 1. Take the first-crossing nodes of P_t>=2^b_j at t<=j. They are prefix-free, so the sum of 2^(-t) over these nodes is at most 2^(-b_j). Exactly this fraction of the length-j words extends a first-crossing node. The bijection gives |A_j|<=2^(j-b_j). This is deterministic counting on a finite tree, not an assumption about independent parities along a single integer orbit.

Multiplying by the maximum weight per start in I_j gives

    2^(-sj)|A_j| <= 2^(-j/25).

Grouping j in blocks of 25 bounds the sum by 25*sum_(h>=0)2^(-h)=50 (the sharper geometric bound is 1/(2^(1/25)-1)). QED.

This estimate applies to all positive starts meeting the specified early excursion condition, independent of their eventual convergence. In particular, the critical mass of any hypothetical counterexamples in their union is finite. It does not bound later excursions.

## 3. The complementary population is not automatically summable

Let L_j=I_j minus A_j and let R_j count starts in I_j with no strict descent below their start during the first j shortcut steps. Choose r_j to be the smallest integer r with 3^r>=2^j. The following lower bound is unconditional:

    R_j >= binom(j,r_j)/j.

Proof. Consider length-j binary words with r_j ones. Assign increments log_2(3)-1 to a one and -1 to a zero, so the total increment is nonnegative. Rotate any such word just after a minimum of its cumulative increment (including the empty prefix). Every prefix of the rotated word has nonnegative increment, also after wrapping around, because the total increment is nonnegative. Thus it has P_t>=1 at every prefix. At most j words map to any chosen rotation. The parity bijection and exact inequality T^t(n)>=P_t*n give the bound. QED.

By Stirling's formula, with p=log_3(2),

    binom(j,r_j)/j = Theta(2^(H(p)*j)/j^(3/2)),
    H(p)= -p*log_2(p)-(1-p)*log_2(1-p) = 0.949955527188... .

The bound for |A_j| has exponent 4/5, strictly smaller than H(p). Hence even after removing A_j, the count of starts with no descent by time j is at least a positive constant times 2^(H(p)*j)/j^(3/2) for sufficiently large j. Their critical weighted sum diverges, since H(p)>21/25. These starts have not hit 1 by time j, but may hit it much later. This is an obstruction to a bit-horizon finite sieve, **not** a lower bound on genuine counterexamples. It holds even if the conjecture is true.

## 4. The outstanding bound

For any schedule k_j, the complete finite-time survivor weight is bounded by

    50 + sum_(j>=1) 2^(-sj) #{n in L_j: tau(n)>k_j}.

An independent summable bound on the latter series would prove Collatz. The estimate in section 2 does not supply such a bound. Section 3 shows why simply choosing k_j=j or using first descent by that time cannot suffice. Low early excursions do not imply a bounded future orbit. Finite cycles have no need to exhibit large excursions. No general cycle or divergent-orbit exclusion is asserted.

## 5. Reproducibility

    python CornfieldLabs_Collatz_Critical_Mass_Extinction.py --out fresh.json
    python CornfieldLabs_Collatz_Critical_Mass_Extinction.py --verify COLLATZ_CRITICAL_MASS_EVIDENCE.json

Default maximum shell: 19 (1,048,575 positive starts including 1). The code uses exact integer operations to test the affine bound, verify the high-excursion counting bound and the rotation lower bound, compare first-descent and coefficient tests, and split finite hitting-time survivors into high- and low-excursion populations at budgets 8j, 16j, and 32j. It independently checks parity bijections through j=14. Stopping-time computation uses the existing Final Harvest module's fail-closed finite audit; it is not an assumption of the mathematical theorems.

The native Agent GI source checks three propositional reports: conditional closure of the split mass, invalidity of the inference from finite high mass alone, and invalidity of the converse implication from finite-time survivor to no descent (the propositional premise assumes matching horizons). These are logical scope checks, not formal proofs of the analytic counting lemmas or counterexamples to Collatz. The two theorems are proved above independently of Agent GI.

Actual initial audit: 1,048,575 starts, 1,763,304 memoized shortcut operations, 18,874,370 prefix operations, 32,766 parity bijection checks, three native Agent GI reports verified. Deterministic replay passed. Runtime may vary. Previous architectures are unchanged and are not re-audited here. Publication priority is not established.

**Final verdict: OPEN.** The high-excursion mass is summable. The low-excursion infinite survivor mass is not bounded by this proof. No universal convergence certificate has been obtained.
"""

# ========================================================================
# README_COLLATZ_DUAL_ARITHMETIC_CLOSURE.md
FILES['README_COLLATZ_DUAL_ARITHMETIC_CLOSURE.md'] = r"""# CornfieldLabs Collatz Omega — Dual Arithmetic Closure

Research prototype. Universal status: **OPEN**. The results below are elementary exact-arithmetic theorems with explicit hypotheses, not a solution of the general conjecture. No publication priority is claimed. Existing local source files, including Agent GI and Ramanujan Protocol, are unchanged and retain their original licenses.

## 1. Definitions

For positive odd x, let U(x)=(3x+1)/2^a(x), a(x)=v2(3x+1). Put x_j=U^j(n), S_j=sum_{i<j}a_i. For a valuation word w of length j, define B(w)=sum_{i=0}^{j-1}3^(j-1-i)2^S_i. Then 2^S_j x_j=3^j n+B(w). In particular B(w) is odd for a nonempty word.

The elementary inequality U(x)+1 <= (3/2)(x+1) follows from a(x)>=1. Inductively x_j+1 <= (n+1)(3/2)^j.

## 2. Rational-shadow height theorem

Let z=a/b be a reduced rational with b>0, 3 not dividing b, z != x_j, and z congruent to x_j modulo 3^j (in Z_3, equivalently 3^j divides b*x_j-a). Define H(z)=max(|a|,b). Then

    3^j <= |b*x_j-a| <= H(z)(x_j+1),
    H(z) >= 2^j/(n+1).

If also gcd(b,6)=1, z is 2-adically odd, and z follows the same next R exact valuations as x_j, let T be the sum of those future valuations. The rational affine map with valuation a is (3z+1)/2^a; it is defined as an accelerated 2-adic map when a is the exact finite valuation. After R steps the two odd outputs have a difference in 2Z_2. Subtracting their affine identities gives v2(z-x_j)>=T+1. Combining with the ternary congruence yields

    2^(T+1) 3^j divides b*x_j-a,
    H(z) >= 2^(j+T+1)/(n+1).

Conversely, a rational z with odd denominator and z congruent to x_j modulo 2^(T+1) follows the prescribed valuations, by induction: subtract the first maps, cancel the exact power of two, and preserve the odd next state. This induction is valid even for negative rational z; it does not assert positivity of its real iterates.

These bounds apply to any j, not only records. If a hypothetical divergent orbit has infinitely many strict coefficient records, and if distinct rational points in its critical kernel shadow the full j ternary digits of those record states, those shadows cannot have subexponential height in j. The same holds a fortiori for joint binary and ternary shadows. There is no established theorem forcing low-height rational shadows of a divergent orbit; ordinary 3-adic accumulation does not imply matching all j digits. No contradiction with divergence follows.

## 3. The canonical rational shadow and its exact denominator

For a strict expansion record j (3^j/2^S_j greater than all previous coefficients), its backwards word is critical as in Singularity Exclusion. Prepend arbitrarily many valuation-one steps at the negative rational fixed point -1 before w. All resulting backwards words are critical. Their endpoint is always

    z_j = (B(w)-3^j)/2^S_j
        = x_j - 3^j(n+1)/2^S_j.

At every extended depth j+h this z_j satisfies the prescribed ternary cylinder congruence, since the affine identity from -1 has a numerator difference divisible by 3^(j+h). Hence z_j belongs to the critical kernel K of Singularity Exclusion. It is distinct from x_j and shares its first j ternary digits. In particular the ternary distance is at most 3^(-j), and exactly 3^(-j-v3(n+1)).

For S_j>v2(n+1), the difference x_j-z_j has strictly negative 2-adic valuation v2(n+1)-S_j. Since x_j is odd, the ultrametric inequality with distinct valuations gives v2(z_j)=v2(n+1)-S_j. The reduced denominator of z_j is exactly

    2^(S_j-v2(n+1)).

So the canonical rational shadows along arbitrarily late records are not even 2-adic integers. This explicit construction explains why the earlier critical kernel cannot simply be identified with a simultaneous positive-integer limit. It does not exclude other shadows or other trajectories. The shadow construction is an arithmetic identity, not a real rational Collatz iteration requiring exact valuations on -1 after the prescribed word changes.

## 4. Clustered-defect cycle theorem

Let u have length l>=1, valuation sum s and intercept B. Put A=3^l, D=2^s. Consider the cycle candidate

    w = u^(k-r) v_1 ... v_r,  1<=r<k,

where each v_i has length l and sum s; at least one differs from u. Set

    L_k = sum_{i=0}^{k-1} A^(k-1-i) D^i,
    Delta = B(v_1...v_r)-B(u^r).

The full cycle denominator is (D-A)L_k. If D<=A there is no positive affine fixed point. If D>A, the full affine numerator equals

    B(w) = B L_k + D^(k-r) Delta.

A positive integer cycle requires (D-A)L_k | B(w). Since gcd(D,L_k)=1, necessarily

    L_k | Delta.

Delta != 0: for words of identical length and total sum, distinct words have a first distinct proper cumulative sum. In the intercept difference, the term with the smaller of these two exponents of 2 has odd coefficient, and every later uncancelled term has higher exponent; its 2-adic valuation is finite. Thus distinct such words have distinct B. Consequently every cycle in this family must satisfy

    D^(k-1) <= L_k <= |Delta|.

For any fixed base and fixed nonempty defect cluster this excludes all sufficiently long repetitions, by an exact computable cutoff. It does not bound a varying cluster's size or cover every cyclic word.

Special case: a single defect block swaps adjacent valuations a,b of u with d=|a-b|>0. Subtraction in the intercept formula gives |Delta|=3^i 2^h (2^d-1) for some i,h>=0. Because gcd(L_k,6)=1, an integer cycle requires L_k | 2^d-1. For d=1 or 2 and k>=2 this is impossible, since l>=2 and L_k>=A+D>3. The proof holds at arbitrary k.

## 5. A single valuation defect with changed total sum

Consider u^k with only its last valuation changed by a nonzero integer d, with the new valuation positive. The numerator remains B L_k, while the denominator E=2^(ks+d)-A^k. If E>0 and an integer cycle exists then E | B L_k. Multiply by D-A to find E | B(D^k-A^k). For d>0 this implies E | B(2^d-1)D^k; for d<0 it implies E | B(2^(-d)-1)2^(ks+d). Since E is odd, both give

    E | B(2^|d|-1).

This excludes candidates not satisfying that exact divisibility. It does not prove that all possible defects or all cycles fail.

## 6. Uniform block-equilibrium theorem

For any fixed block length l, a word with sum s has maximum possible intercept

    B_max(l,s)=3^(l-1)+2^(s-l+1)(3^(l-1)-2^(l-1)).

Indeed every proper cumulative sum S_j <= s-l+j; all maxima are attained simultaneously by the word (s-l+1,1,...,1). Substitute these bounds into B and sum the geometric series (also valid for l=1).

A coefficient-contracting block has 2^s>3^l. The smallest such s is s0=bit_length(3^l). With A=3^l, its real fixed point is B/(2^s-A). The upper bound B_max(l,s)/(2^s-A) is decreasing in 2^s: its numerator is c*2^s+b with c>=0,b>0, and the derivative of (c*t+b)/(t-A) is -(c*A+b)/(t-A)^2. Therefore every contracting block of length l, regardless of its valuation word or its total s, has fixed point <=

    C_l = B_max(l,s0)/(2^s0-3^l).

Suppose a tail of a positive integer trajectory can be partitioned into consecutive blocks of length l, each satisfying coefficient contraction. For aligned states y_i, each block has slope q_i<=q_max=3^l/2^s0<1. The bound on its fixed point implies

    max(y_(i+1)-C_l,0) <= q_max max(y_i-C_l,0).

Positive integers have a strictly positive minimum distance above the fixed rational C_l. Thus an aligned state eventually lies at or below floor(C_l), after which all aligned states remain below C_l. This excludes divergence for every fixed l under the stated eventual contraction hypothesis (bounded aligned states force repetition). To establish convergence to 1 instead of any cycle, verify all positive odd starts <=floor(C_l). Strong induction using first descent suffices.

The program checked all 142,315 positive odd starts from 3 through 284631 for a strict descent, independently of the other sampled controls. This verifies convergence for every positive odd start up to 284632, and max_{1<=l<=28} floor(C_l)=284632. Thus:

**Every positive odd trajectory that eventually admits a partition into contracting blocks of any one fixed length l<=28 reaches 1.** This quantifies over unbounded starting integers and times. A hypothetical counterexample, including a cycle, must have infinitely many coefficient-expanding aligned blocks for every l<=28 and every phase. For any hypothetical divergent orbit, the same statement holds for every fixed l without a finite verification assumption. Expanding blocks cannot be assumed absent; therefore these statements do not complete Collatz.

For a cycle one can also use a sharper ceiling restricted to its actual block intercepts. If all aligned blocks have the same S with 2^S>3^l, their boundary values lie between min B_i/(2^S-3^l) and max B_i/(2^S-3^l), by the extremal cyclic recurrence. If the interval width is less than 2, its odd boundary values all coincide. Then the trajectory is already periodic with period dividing l; all its aligned valuation words coincide. This excludes a primitive cycle spanning multiple distinct blocks in that class.

## 7. Actual local audit and limits

Run with Python 3 from the bundle directory:

    python CornfieldLabs_Collatz_Dual_Arithmetic_Closure.py audit --out new.json
    python CornfieldLabs_Collatz_Dual_Arithmetic_Closure.py verify COLLATZ_DUAL_EVIDENCE.json --pin 9e17f01dc93651cd0005db99927c074719010b22167a984d6d844497e7c49c18

All mathematical calculations in the audit use integer arithmetic or fractions. The rational-shadow experiments use actual odd trajectories and rational numbers constructed to share finite windows, not actual divergent orbits. The cycle counts are candidate words, not distinct cycles. The exact full-cycle criterion is independently compared with the weaker clustered-defect conditions. Agent GI is the original supplied implementation, invoked through solve_job and verify_report. It certifies an elementary algebra identity and abstract logic, not the number-theoretic theorems themselves. Its negative result is an abstract countermodel, not a Collatz counterexample. The certificate chain detects the specific tested alteration; replay re-executes the finite audit. No independently authored formal verifier or peer-review assessment is claimed.

Remaining universal obligations: exclude actual trajectories sustaining unbounded-height shadows and infinitely recurring expanding blocks, and exclude positive integer cycles with general valuation words. The present results do not establish either. No assumptions about randomness, equidistribution of all integer orbits, rationality of all kernel points, or universal termination are silently added.
"""

# ========================================================================
# README_COLLATZ_FINAL_HARVEST.md
FILES['README_COLLATZ_FINAL_HARVEST.md'] = r"""# CornfieldLabs Collatz Omega XX — The Final Harvest

**Research status: OPEN.** This is the twentieth dedicated Collatz module and a consolidated, reproducible research archive. It does not assert a universal proof. It tests the proposed critical-mass route, proves two limitations on that route, and verifies a finite range. The earlier nineteen modules and their evidence are archived unchanged; their mathematical claims have not all been independently re-audited in this final module.

## 1. Definitions and the exact final target

Use the shortcut Collatz map T(n)=n/2 if n is even and T(n)=(3n+1)/2 otherwise. Hitting 1 under T is equivalent to hitting 1 under the usual unshortened Collatz map. Let tau(n) be the first time at 1, or infinity if it is never reached. Set E={n>=1:tau(n)=infinity} and s=21/25.

Krasikov and Lagarias, *Bounds for the 3x+1 Problem using Difference Inequalities*, Acta Arithmetica 109 (2003), 237–258, prove that for any fixed positive integer a prime to 3, at least X^0.84 integers <=X eventually hit a, for all sufficiently large X depending on a. Reference: https://arxiv.org/abs/math/0205002 ; the fixed-target statement is also in https://websites.umich.edu/lagarias/doc/krasikov.pdf . This published theorem is an external mathematical input, not re-proved by this code.

If E is nonempty, it contains an a prime to 3: any integer divisible by 3 can first be halved until odd, then its next odd-operation image (3m+1)/2 is prime to 3. All ancestors of a belong to E. Thus E(X)>=X^s eventually. Tonelli's theorem for nonnegative terms gives

    sum_(n in E) n^(-s) = s integral_1^infinity E(t)t^(-s-1) dt = infinity.

Consequently, a finite upper bound on that series would establish Collatz, eliminating both divergent trajectories and nontrivial cycles. Neither a finite computation nor a counting bound restricted to record-minimum starting states supplies this upper bound.

For each integer j>=1 let I_j=[2^j,2^(j+1)) intersect N, and let N_j(k)=#{n in I_j:tau(n)>k}. For any sequence of nonnegative integer traversal budgets k_j,

    sum_(n in E) n^(-s) <= sum_(j>=1) 2^(-sj) N_j(k_j).

In particular a uniform upper estimate N_j(k_j)<=C 2^(sj)/j^2 for all sufficiently large j would prove the conjecture. The finite initial shells are harmless. This is a sufficient condition on *all* finite-time survivors, not merely on never-descending trajectories. It is the target of the twentieth architecture.

## 2. A rigorous finite-time survivor lower bound (new derivation in this module)

For any j>=1 and h>=1, the exact bound is

    N_j(j+h) >= sum_(0<=r<=j, 3^r>2^h) binom(j,r).

Proof: every length-j shortcut parity word occurs exactly once on I_j. The parity word of length j is constant on a residue class modulo 2^j. Lifting the class from depth j to depth j+1 gives endpoints separated by 3^r, an odd number, so the two lifts have opposite next parity. Induction gives the bijection. If the word has r odd operations, the affine formula (or repeated inequalities) gives T^j(n)>=3^r*n/2^j>=3^r. If the trajectory has hit 1 by time j, its value at j is either 1 or 2. If it hits 1 between times j and j+h, the inequality T(x)>=x/2 implies T^j(n)<=2^h. Since h>=1, both alternatives contradict 3^r>2^h. Hence all those parity words give survivors. No independence assumption is used.

For p in (1/2,1), write H(p)=-p log2 p-(1-p) log2(1-p). Let p_s be the unique value with H(p_s)=s. Define

    c_s = 1+p_s log2(3)
    b_s = log2(3)/(2 log2(p_s/(1-p_s))).

For s=21/25, numerically p_s=0.731018051671158..., c_s=2.158636199249026..., b_s=0.549419388918156... . These displayed numerical constants are approximations; the definitions are exact.

**Time-budget obstruction.** If k_j<=c_s*j+b*log2(j)+O(1) for all sufficiently large j, with b<=b_s, then the sum of finite-survivor shell weights diverges:

    sum_(j>=1) 2^(-sj) N_j(k_j)=infinity.

Proof: monotonicity allows replacing a smaller budget by the floor of the stated upper budget, including a fixed additive constant. Set h=k_j-j for this replacement, which is >=1 for large j. The first r satisfying 3^r>2^h is floor(h/log2(3))+1, hence

    r=p_s*j + (b/log2(3))*log2(j)+O(1).

Using Stirling's formula at r/j near p_s gives

    binom(j,r) = Theta( j^(-1/2) 2^(j H(p_s))
                         * j^(b H'(p_s)/log2(3)) ).

The Taylor remainder in the exponent is O((log j)^2/j), tending to zero. Here H'(p_s)=log2((1-p_s)/p_s)<0. The lower bound on a weighted shell term is therefore a constant times j^(-1/2-b log2(p_s/(1-p_s))/log2(3)). The series diverges if its exponent is <=1, which is exactly b<=b_s. The same lower bound, up to 2^(-s), applies to the sum of the actual weights n^(-s) of the finite survivors, not just the dyadic upper weighting. QED.

This theorem holds even if Collatz is true. It does not lower-bound the population of genuine counterexamples. It says that a finite-time shell proof of the proposed type cannot work with such a short schedule. For example, floor(17j/8) is insufficient. A schedule exceeding the threshold is only a necessary design improvement, not sufficient for summability. The ordinary Collatz conjecture does not assert a uniform logarithmic bound on total stopping time.

## 3. A weighted inverse-operator obstruction

Let w(n)>0 satisfy w(n)>=c*n^(-s) for some fixed c>0 and all n>=3. Suppose a proposed proof tries to find q<1 such that every y>=3 satisfies

    sum_(x>=3:T(x)=y) w(x) <= q*w(y).

There is no such w and q at s=21/25.

Proof: choose the known convergent target y=5, which is not divisible by 3. The reverse iterates at different depths are disjoint, since otherwise 5 would be periodic; in fact 5 -> 8 -> 4 -> 2 -> 1. Every ancestor is >=3. At inverse depth d the total weight is at most q^d*w(5), by induction. Summing over d, all ancestors would have finite total w-mass bounded by w(5)/(1-q), and therefore finite n^(-s)-mass. But the Krasikov–Lagarias theorem applied to 5 and the preceding integral identity show that this latter mass diverges. Contradiction. QED.

This rules out a whole class of uniformly subcritical local inverse operators even on a basin already known to converge. It does not rule out forward or nonlocal methods, or inequalities that genuinely distinguish counterexample populations from convergent basins. The obstacle is not an artificial verifier restriction.

## 4. Actual final audit

The default invocation verifies first hitting times for every n=1,...,8,388,607 using exact shortcut integer operations and memoized previously verified paths. A computational cap of 4096 new operations per unresolved path is fail-closed; no path exhausted it. The cap is not a hypothesis of either theorem. The implementation replays 32,766 starts without the memo table and checks 32,766 parity words, including their exact binomial distributions. It independently checks the finite shell lower bound across all tested horizons. The finite partial mass sums are conservative exact rational upper bounds, using 2^(-floor(21*j/25)) >= 2^(-sj), not a bound on the infinite tail.

The audit also enumerates 15,745 distinct reverse states of the known convergent target 5 through depth 28. Those are not counterexamples. Their rational dyadic weight lower bounds are stored in the evidence. The proof of divergence of that basin's critical mass uses the external inverse theorem, not this finite sample.

Agent GI's actual source is included unchanged. Four native logical reports are checked using its own verify_report method. They establish conditional critical-mass closure, reject the inference from certified finite shells alone to summability of the untested infinite tail, verify the abstract inverse-contraction contradiction, and verify the conditional shell-cover implication. The DISPROVED report is a logical countermodel to a proposed implication, not a counterexample to Collatz. Agent GI has not formally proved the analytic lemmas above or the universal conjecture. Its native proof rules must not be interpreted as an oracle for unbounded arithmetic.

The largest tested shell has j=22 (4,194,304 starts); its maximum shortcut stopping time is 416. The exact survivor counts at budgets floor(17j/8), 4j, 8j, 16j, and 32j are respectively 4,117,161; 2,682,250; 194,708; 41; and 0. All tested shells have zero survivors at budget 32j. This is a finite observation only; it supplies no uniform bound beyond the tested shells.

## 5. Reproduction and archive

    python CornfieldLabs_Collatz_Final_Harvest.py --out fresh.json
    python CornfieldLabs_Collatz_Final_Harvest.py --verify COLLATZ_FINAL_HARVEST_EVIDENCE.json

Optional --max-shell changes the finite audit range (3 to 23). Evidence replay must use the same shell depth as the original audit. The default is 22. The JSON records SHA-256 hashes of all twenty dedicated source files and the native Agent GI source. It can be compared by deterministic replay; it is not a certificate of a universal theorem. The twenty Collatz modules, their READMEs and prior evidence, and the two supporting engines are included in the archive. Original module files were not modified. The archive is not a fresh re-verification of every prior result.

## 6. Final verdict

Established: the critical-mass conditional proof, the exact finite-survivor lower bound and its logarithmic schedule obstruction, the impossibility of the stated uniformly subcritical inverse-weight method, and the finite verified starting range.

Unestablished: an independent upper estimate summable over all shells. Without it or another complete exclusion argument, neither all divergent trajectories nor all nontrivial cycles have been excluded. The conjecture remains OPEN in this engine. Publication priority for the derived scoped lemmas has not been investigated. No peer-review condition or software restriction is the reason for that verdict.
"""

# ========================================================================
# README_COLLATZ_INVERSE_BASIN_COMPLETION.md
FILES['README_COLLATZ_INVERSE_BASIN_COMPLETION.md'] = r"""# CornfieldLabs Collatz Omega — Inverse Basin Completion

Status: exact scoped theorems; universal Collatz convergence OPEN.

## Mixed-modulus target transport

Use the accelerated odd map U(x)=(3x+1)/2^v2(3x+1). For a finite word w of R positive valuations write A=3^R, D=2^S, B=sum_{j=0}^{R-1} 3^(R-1-j)2^(a_0+...+a_{j-1}), so D U^R(x)=Ax+B. Fix any positive odd z not divisible by 3, h>=0 and integer r. Set M=3^(R+h) and c=(Ar+B)D^(-1) mod M (use c=0 for M=1).

The number 2 generates the units modulo 3^k for every k>=1: its order modulo 3 is 2, and v3(4^(3^j)-1)=j+1 follows inductively by factoring u^3-1 for u=1 mod 3. Hence the equation

    2^e z = 1+3c (mod 3M)

has a unique solution modulo 2M. Choose 1<=e<=2M. Then y=(2^e z-1)/3 is a positive odd integer with U(y)=z, and y=c mod M. The value x=(Dy-B)/A is integral, and x=r mod 3^h.

To check positivity, oddness and the prescribed valuations, reverse the word starting from y. The affine congruence D y=B mod 3^R gives 2^(a_(R-1)) y=1 mod 3, by first canceling the common power of 2 in the surviving final term of B. Thus (2^(a_(R-1)) y-1)/3 is integral, positive and odd. Cancel the last affine step; the remaining congruence holds modulo 3^(R-1). Induction gives all inverse steps, whose exact valuations follow because their endpoints are odd. This proves U^(R+1)(x)=z. The empty word is allowed.

The exponents e+2M t for t>=0 give infinitely many strictly increasing starts satisfying the same requirements. The start also belongs to the unique odd cylinder for w modulo 2^(S+1): the identity Dy=Ax+B with y odd implies Ax=D-B mod 2D, and A is odd. For any prescribed odd residue modulo 2^k, take any positive odd representative and follow its valuations until S>=k-1. The resulting cylinder is contained in that residue class. Consequently every positive odd target prime to 3 has infinitely many ancestors in every odd residue class modulo 2^k 3^h. This extends the preceding completion construction to arbitrary targets and simultaneous ternary restrictions. The general qualitative sufficiency of arithmetic progressions was already established by Kenneth Monks (2006); no novelty is claimed for density.

## Quantitative local basin lower bound

For fixed w,h,r the bridge above with the least positive exponent is injective in z: the map U^(R+1) recovers z from x. Also

    0 < x < D 2^(2M) z / (3A) = C z.

Use the published 2003 Krasikov–Lagarias theorem: for any fixed positive a not divisible by 3, at least X^0.84 integers <=X hit a under the shortcut map for all sufficiently large X (depending on a). This is an external theorem, not re-proved by the audit.

Strip factors of 2 from each of those starts. If the resulting odd m is divisible by 3, replace it by U(m); otherwise retain m. The result z is an odd ternary unit in the basin of a when a is odd, and z<=3X/2+1. At most 1+floor(log2(3X+1)) odd m can map to a given z (one m=z, plus possible predecessors), and at most 1+floor(log2 X) original integers can have the same odd part. Thus at least X^0.84/((1+floor(log2 X))(1+floor(log2(3X+1)))) distinct unit targets arise. Applying the fixed bridge injectively yields, in any fixed odd class modulo 2^k 3^h, a count >= c_a,w,h X^0.84/(log X)^2 for sufficiently large X, with a positive constant. This is a lower bound, not positive natural density.

If any positive integer fails to reach 1, its odd trajectory has a positive odd successor a not divisible by 3 that also fails. Every ancestor of a fails. Therefore the same local lower bound holds for the complement of the basin of 1 in EVERY fixed odd mixed residue class. It applies both to a divergent orbit and to a nontrivial positive cycle.

## Attempt at closure and exact obstruction

A sufficient independent result would be an upper bound O(X^s), with some s<0.84, for the number of nonconvergent starts in just one fixed odd mixed residue class. More sharply, a bound o(X^0.84/(log X)^2) even along an unbounded sequence of cutoffs in that class would contradict the local lower bound if a counterexample existed. This would prove Collatz. Neither upper bound has been obtained. The ordinary almost-all results on attaining small values do not provide such a bound on nonconvergent starts.

The bridge also explains why finite congruence saturation alone cannot prove universal convergence: IF another basin exists, it has the same saturation property. This is a conditional obstruction, not evidence of an actual second basin. The Agent GI logic job tests the abstract density-to-equality implication, not the Collatz conjecture itself. The polynomial job checks a basic algebra identity only. Its verified conditional count-gap job is propositional logic, not a proof of the analytic estimates.

## Reproduction

Requires Python 3.8+ and the included previous Burst Extinction module, original Ramanujan Protocol and Agent GI source. Run:

    python CornfieldLabs_Collatz_Inverse_Basin_Completion.py audit --out fresh.json
    python CornfieldLabs_Collatz_Inverse_Basin_Completion.py verify COLLATZ_BASIN_EVIDENCE.json --pin 4fb1cb6ec2b888eead7781c04cdb221a6f5d87558e9d62104a0f94f7de8a614a

The audit verifies discrete logs, arbitrary-target mixed residue bridges, independent forward iteration, injection and explicit height bounds, and GI reports. The initial replay failed because an example used a Python tuple that JSON round-tripped as a list. Normalizing to a list repaired the serialization and both fresh audit and deterministic replay passed. Replay re-executes finite checks; it is not an independent formalization of the infinite theorems. No previous source file was changed. The count lower bound uses an external theorem. Publication priority for the quantitative construction has not been established.

References:
- K. G. Monks, The sufficiency of arithmetic progressions for the 3x+1 conjecture, Discrete Mathematics (2006), https://monks.scranton.edu/content/pubs/SufficiencyRev4.pdf
- I. Krasikov and J. C. Lagarias, Bounds for the 3x+1 problem using difference inequalities, Acta Arithmetica 109 (2003), 237–258, https://arxiv.org/abs/math/0205002
"""

# ========================================================================
# README_COLLATZ_OMEGA.md
FILES['README_COLLATZ_OMEGA.md'] = r"""# CornfieldLabs Collatz Omega
## A Ramanujan Protocol arithmetic experiment

This additive module imports the existing Ramanujan Protocol's canonical JSON,
hash-chain and replay helpers. The Collatz mathematics is implemented separately;
Agent GI and the SAT/Hardy solvers are not invoked. No existing file is modified.

The ordinary Collatz conjecture is OPEN. This experiment establishes a finite
induction result and exact residue-class descent coverage, not universal convergence.
The shortcut Collatz map is T(n)=n/2 for even n and (3n+1)/2 for odd n.

### Mathematical certificate

For a parity word of length k with o odd steps, T^k(n)=(3^o n+B)/2^k.
The next bit e updates B to (1+2e)B+e 2^k. Each word determines one residue
class modulo 2^k: replacing a representative by n+2^k leaves its first k bits
unchanged and changes its kth iterate by the odd integer 3^o, flipping the next
bit. This proves the parity-vector bijection by induction.

A prefix with 3^o<2^k descends strictly whenever n>floor(B/(2^k-3^o)).
Discard each word on its first slope contraction. Counts and maximum B can be
aggregated by odd-step count, because both successor maps for B are increasing
and each extension has a unique parent. The maximum intercept gives an exact
worst threshold across the discarded prefixes. The checker separately gathers
predecessors rather than distributing successors, and exhaustively validates
all small parity classes through depth 12. For depth 4096 the maximum threshold
is 620858. All starts up to 1000000 descend (or equal 1), verified by strong
induction with exact integers. Hence a least positive counterexample, if any,
must lie in the remaining slope-survivor classes modulo 2^4096. The same bound
applies to the density of all starts that have not descended within 4096 steps
apart from the finite small starts. It does not directly bound the density of numbers that fail to reach 1: a number
can descend yet not eventually reach 1.

The remaining slope-survivor fraction is about 7.956035195585e-67; the exact
numerator has 1167 digits. This is a fraction of residue classes, not a probability
that the conjecture is false. The recurrence is a finite version of classical
coefficient stopping-time analysis (Terras/Everett); novelty of the method is
not asserted. See https://mathworld.wolfram.com/CollatzStoppingTime.html .

A fixed finite descent horizon cannot suffice: for every k, n=2^k-1 has k
consecutive odd shortcut steps, T^j(n)=3^j 2^(k-j)-1>n for 1<=j<=k (k>=1). For n>1 choose n congruent to -1 mod 2^k and divisible by 3.
Such n may later converge; the examples are counterexamples to uniform bounded
first descent, not to Collatz. The unresolved obligation is to show that every
positive n>1 eventually descends, with a horizon depending on n if necessary.

### Reproduce

Place this file alongside the original `CornfieldLabs_Ramanujan_Protocol.py`.
Python standard library only. No original SAT dependencies need be loaded.
The run writes a JSON record, and verify expects the independently retained
ledger pin and exactly matching source versions. The pin is an integrity
reference, not a signature, mathematical proof or timestamp. The producer and
checker are separate recurrences within one file, not independently audited
implementations. They were tested locally; Android performance is untested.

```
python CornfieldLabs_Collatz_Omega.py run --out COLLATZ_OMEGA_EVIDENCE.json
python CornfieldLabs_Collatz_Omega.py verify COLLATZ_OMEGA_EVIDENCE.json --pin ba3e615c12c2a3ef39b7071fae4a1aed6872711710f0bdd1888c24d71c59855a
```

Use `--depth 128 --limit 100000` for a quick smaller run. Save its new pin.
The verifier recomputes exact counts and finite descent, and rejects modified
counts even if the integrity check is bypassed. A fresh run of the same source
and parameters has a deterministic pin. The original Ramanujan source and
Evidence Freezer are unchanged. No Freezer archive or Husk encryption was run.
"""

# ========================================================================
# README_COLLATZ_PERSISTENT_DESCENT.md
FILES['README_COLLATZ_PERSISTENT_DESCENT.md'] = r"""# CornfieldLabs Collatz Omega Phi — Persistent Descent

An additive Ramanujan Protocol experiment. Exact bidirectional descent and adaptive residue-class interval coverage. Collatz remains OPEN. Original files unchanged. Python standard library only; place the new module beside `CornfieldLabs_Collatz_Omega.py` and `CornfieldLabs_Ramanujan_Protocol.py`. The latter provides the ledger, not a general Collatz solver; Agent GI, Hardy, and the SAT engines are not invoked.

## The bridge theorem

Use the shortcut map T(n)=n/2 for even n and (3n+1)/2 for odd n. If x=T^k(n) and x=2 (mod 3), then u=(2x-1)/3 is a positive odd integer and T(u)=x. If u<n, the orbit of n shares a future with a smaller start. Strong induction shows n reaches 1 if every smaller positive start reaches 1. This does not require the forward orbit of n to have descended yet.

For example, 15 -> 23 -> 35 -> 53 -> 80 -> 40 -> 20. The smaller start 13 -> 20 joins that trajectory while every listed forward iterate of 15 is greater than 15. This supplies an induction certificate, not an actual forward descent at that moment.

For a parity prefix let x=(A*n+B)/D, A=3^o, D=2^k. Direct descent is certified if (D-A)n>B. The backward bridge is certified if x=2 mod 3 and (3D-2A)n>2B-D. When the coefficient on the left is positive, a threshold certifies an entire arithmetic class above it. At depth zero, n=2 mod 3 is already certified by the bridge for n>1.

Parity words correspond bijectively to residues modulo 2^k; adjoining the starting residue modulo 3 yields disjoint classes modulo 3*2^k. The current iterate residue updates as r -> -r mod 3 on an even step and r -> 2 on an odd step. Thus the symbolic recurrence groups surviving prefixes by (odd count, current residue), retaining their counts and maximum affine intercepts. The maximum intercept is sufficient because both successor intercept updates are increasing and the pruning condition depends only on the state. The destination-based gather recurrence independently reconstructs the counts, with brute residue controls through depth 10.

The finite coverage algorithm splits an arithmetic progression by the current parity. The image of the progression remains affine, with odd stride (initial stride 3), and the endpoint inequalities guarantee the relevant inequality everywhere on it. The initial three progressions partition [2,limit]. Every certified leaf refers to a strictly smaller positive start, directly or by joining its orbit. A separate affine-numerator implementation replays the full coverage. Strong induction proves convergence within the covered range. A depth cap is an unresolved error, never a success.

## Recorded results

- 2,048 symbolic steps; direct survivor fraction 1.582974380826e-35, bridge survivor fraction 8.395389172055e-36. The bridge removes about 46.96% of the previously surviving classes at that depth. Both threshold bounds are 238670, included in the finite verified range.
- All starts 2 through 16,777,216 certified by both finite methods. Direct tree: 6,080,690 nodes, 410,235 leaves. Bridge tree: 3,293,494 nodes, 225,174 leaves. In the bridge tree 6,076,372 starts were certified through shared-future bridges and 10,700,843 through direct descent. Both reached maximum depth 287. Counts are traversal nodes, not bit-operation counts or a universal complexity result.
- Separate exact replay passed, as did tampered-ledger rejection and rejection of a false mathematical count with hash checking bypassed.
- Local combined production and verification run: 29.457 seconds. Not a record Collatz verification bound; published distributed computation has verified much larger ranges (David Barina, *Improved verification limit for the convergence of the Collatz conjecture*, 2025, https://doi.org/10.1007/s11227-025-07337-0).

## Remaining obstruction

For every k choose a positive n congruent to -1 mod 2^k and 0 mod 3. The first k shortcut steps are all odd and increasing. At each of these steps the bridge's odd predecessor is the preceding iterate, which is not smaller than n. At depth zero the residue excludes the bridge. Thus neither the direct rule nor the single inverse bridge can prove universal convergence in a fixed finite horizon. This is not a counterexample to Collatz. Infinite positive-integer survivors have not been excluded. The next research target is adaptive multi-step common-future certificates, with a universal termination argument. This work uses elementary inverse Collatz and classical coefficient stopping-time mathematics; no novelty claim for these individual identities.

## Reproduce

```
python CornfieldLabs_Collatz_Persistent_Descent.py run --depth 2048 --limit 16777216 --out COLLATZ_PERSISTENT_EVIDENCE.json
python CornfieldLabs_Collatz_Persistent_Descent.py verify COLLATZ_PERSISTENT_EVIDENCE.json --pin 4026450c7818d18398e421d885ccf662380f2389d7d2098bdb6540d5e84bb4f7
```

Choose a new output name for a fresh run. The verifier checks matching source hashes, independent recurrences, coverage, and the ledger against the supplied pin. This is an integrity reference, not a signature or trusted timestamp. Runtime and memory depend on the device; Android untested. A quick run can use `--depth 128 --limit 100000`. Finite survivor fractions are densities of residue classes satisfying the specified coefficient rules, not probabilities of the conjecture being false or bounds on the density of all nonconverging integers.

Research experiment for CornfieldLabs LLC, December 2026.
"""

# ========================================================================
# README_COLLATZ_POPULATION_COLLAPSE.md
FILES['README_COLLATZ_POPULATION_COLLAPSE.md'] = r"""# CornfieldLabs Collatz Omega — Counterexample Population Collapse

**Status: OPEN.** The population transfer theorem below is proved, but the upper bound necessary to finish Collatz is not. This development uses the inverse transport construction from the preceding module and the published Krasikov–Lagarias lower bound. No publication priority is asserted.

## 1. Transfer between a global population and any fixed mixed residue class

Let T be the shortcut Collatz map, U the accelerated odd map, E the set of positive integers that never reach 1, E(X) its counting function, and V(X) the count in E of positive odd integers prime to 3. Membership of E is invariant along forward or backward Collatz edges. Let A be an odd residue class modulo 2^k 3^h, k>=1, h>=0; write E_A(X) for its count. Fix the finite valuation word w associated with A by the previous inverse basin construction. If w has length R and total valuation S, put M=3^(R+h), D=2^S, A0=3^R. That construction maps any positive odd ternary unit z to a positive odd integer x in A with U^(R+1)(x)=z and x<C z, with C=max(1,D*2^(2M)/(3*A0)). The map is injective, since the prescribed number of accelerated steps recovers z. In particular V(Y)<=E_A(CY). The constant can be enormous but is independent of z and Y.

For each positive integer n, uniquely write n=2^b m, m odd. If 3 does not divide m, use z=m. Otherwise use z=U(m), which is an odd ternary unit. In the latter case let a=v2(3m+1)>=1. Then m=(2^a z-1)/3 >= 2^a z/6. Thus n>=2^(a+b) z/6. A bad n maps to a bad z. For fixed z and b in the first case, or fixed z,a,b in the second, there is at most one possible n. Grouping by j=b or j=a+b respectively gives the exact upper estimate

    E(X) <= sum_{j>=0} (j+1) V(6X/2^j)
         <= sum_{j>=0} (j+1) E_A(6CX/2^j).

Counts below 1 vanish. No probability assumption is involved.

## 2. Removing logarithmic losses in the limsup criterion

For any s>0 write L_A=limsup_{X->infinity} E_A(X)/X^s. If L_A is finite, the normalized function is globally bounded for X>=1 (and zero below 1). Dominated convergence for limsups, or a finite truncation followed by a geometric tail bound, now proves

    limsup E(X)/X^s <= (6C)^s L_A / (1-2^(-s))^2.

If L_A is infinite the inequality is automatic. Since E_A(X)<=E(X), E(X)=o(X^s) if and only if E_A(X)=o(X^s); the same holds for O(X^s).

Krasikov and Lagarias, Bounds for the 3x+1 Problem using Difference Inequalities, Acta Arithmetica 109 (2003), show that the inverse population of any fixed positive integer prime to 3 contains at least X^0.84 integers up to X for sufficiently large X. If E is nonempty, take an odd ternary unit on the forward orbit of one member of E. Its inverse population is in E, so E(X)>=X^0.84 for all sufficiently large X. It follows that for s=0.84,

    limsup E_A(X)/X^s >= (1-2^(-s))^2/(6C)^s > 0.

This is a limsup lower bound, not an all-cutoff lower bound. The earlier all-cutoff bound with logarithmic losses remains a separate result. An independent bound E_A(X)=o(X^0.84) would suffice to prove Collatz. The present argument does not establish that bound.

## 3. Critical Dirichlet mass

For any subset F of positive integers write Z_F(s)=sum_{n in F} n^(-s), interpreted in [0,infinity]. Summation of the same pointwise injection estimates over n yields

    Z_E(s) <= 6^s/(1-2^(-s))^2 * Z_V(s)
            <= (6C)^s/(1-2^(-s))^2 * Z_(E intersect A)(s).

Here Z_V denotes the sum over the underlying odd ternary unit subset of E. The opposite bound Z_(E intersect A)(s)<=Z_E(s) holds by inclusion. If E is nonempty, E(X)>=X^0.84 eventually implies Z_E(0.84)=infinity by partial summation (equivalently Tonelli's identity Z_E(s)=s integral_1^infinity E(t)t^(-s-1)dt). Consequently Z_(E intersect A)(0.84)=infinity for every fixed odd mixed residue class. Finite critical mass in any one such class would suffice for the universal conjecture. This is another sufficient condition, not a proof that the mass is finite. Little-o count alone does not generally imply finite critical mass.

## 4. An attempted upper bound: the scope obstruction

Let L be the set of n>1 whose T-orbit never falls below n. For an integer n in the shell [2^k,2^(k+1)), suppose the first k shortcut operations never go below n. If o of the operations are odd, then

    1 <= T^k(n)/n <= (3+1/n)^o/2^k.

Since o<=k and (1+1/(3n))^k<3, necessarily 3^(o+1)>2^k. Define a=log_3(2). Thus o>a*k-1. Every length-k parity word corresponds to a unique residue modulo 2^k, and the shell contains one representative of each. For completeness, induct on k: lifting a residue modulo 2^k to its two residues modulo 2^(k+1) gives two endpoints after k steps differing by the odd number 3^o; they have opposite next parity. This gives the bijection from the length-zero base case.

The shell therefore has at most sum_{o>a*k-1} binom(k,o) survivors. With H(p)=-p log2(p)-(1-p) log2(1-p), Stirling's estimate and the geometric bound for the upper binomial tail give O(2^(k H(a))/sqrt(k)) for large k, because a>1/2 and the threshold differs from a*k by less than one. Summing dyadic shells gives

    # {n<=X: n in L} = O(X^H(a)/sqrt(log X)),
    H(a)=0.9499555271883305... .

This is a standard parity-counting style estimate, not a claimed novelty. Its exponent is higher than 0.84. More fundamentally, L is a subset of E (if n>1 never descends below itself, it cannot reach 1), not a superset. If there were a bad n, then 2n would also be bad and would descend in one step. So a sieve for never-descending initial states is not a sieve for all of E. Every bad trajectory has a least positive value m>1, and that value belongs to L. Conversely, the inverse basin of every member of L lies in E. Thus E is the union of the inverse basins of L. Counting the roots alone supplies no upper bound for the union of their inverse populations.

The attempted direct parity-sieve route therefore fails at two independent places: its exponent is insufficient, and its counting domain is incorrect for the required bound. A proof must add genuine control of the inverse populations of the hypothetical record minima, not simply apply a sharper parity count to those roots.

## 5. Reproduction and scope

The Python audit tests 100,000 unit-target decompositions, 160 geometric counting majorants on artificial selected target sets (not actual counterexamples), 1,980 local bridge injections, 1,398,016 shell starts, 8,190 parity words, and two native Agent GI logical reports. The GI reports check conditional mass closure and reject the reversed inclusion between record minima and bad states. They do not formally prove the analytic counting estimates or disprove Collatz. The finite checks and deterministic replay do not establish an infinite upper bound.

Run in the bundle directory:

    python CornfieldLabs_Collatz_Population_Collapse.py --out fresh.json
    python CornfieldLabs_Collatz_Population_Collapse.py --verify COLLATZ_POPULATION_EVIDENCE.json

Reference: Krasikov and Lagarias, arXiv:math/0205002, https://arxiv.org/html/math/0205002v1 (published 2003). The previous mixed-residue construction is in the included Inverse Basin Completion module. No previous source file was modified.
"""

# ========================================================================
# README_COLLATZ_RECURSIVE_CLOSURE.md
FILES['README_COLLATZ_RECURSIVE_CLOSURE.md'] = r"""# Collatz Omega Xi — Recursive Arithmetic Closure

An additive, exact-arithmetic research experiment. Universal Collatz convergence is OPEN. The original CornfieldLabs files are unchanged. The extension follows the Ramanujan Protocol challenge-and-repair philosophy, but does not import Agent GI or the original protocol.

## Universal soundness of a joining certificate

Use T(n)=n/2 for even n, (3n+1)/2 for odd n. If 1<=m<n and T^j(n)=T^k(m), n converges provided all smaller positive integers converge. Strong induction proves Collatz if such a certificate exists for every n>1. Conversely, if Collatz holds, take m=1 and k=0. Thus universal certificate existence is equivalent to Collatz; it is not established by this reduction.

For an arithmetic progression N=r+M*t, t>=0, a candidate word consists of j forward steps followed by inverse E(x)=2x and O(x)=(2x-1)/3, the latter permitted when x=2 mod 3. Track the exact affine expression (A*N+B)/D, beginning with (A,B,D)=(1,0,1). Each forward branch is uniform if the current image increment A*M/D is an even integer. An odd inverse branch is uniform if the image of r is 2 mod 3 and the increment is divisible by 3. Even inverse is always legal. These conditions prove legality at every integer t>=0, not merely sampled points.

If A<=D and 0<A*r+B<D*r at the final state, the endpoint is strictly below N for all t>=0 (A>0). Every legal inverse step joins the same forward orbit. This proves the entire progression has smaller joining witnesses. The producer tracks base and stride; a separate checker tracks A,B,D directly. The checker uses exact integers and does not call the search.

Example: for every t>=0, n=128t+95 and m=96t+71 satisfy T^7(n)=T^5(m)=243t+182. The forward parity words are 1111100 and 11101 respectively (1=odd). All parities are invariant over t because the input strides are divisible by the corresponding powers of 2. Since m<n, the whole progression is certified. This is an exact identity, not a claim of publication priority.

## Results

The largest audit considers 995,328 classes modulo 2^12*3^5. Each representative is the smallest member at least 2. 940,410 classes have a forward certificate, 22,761 a single odd inverse certificate after a forward prefix, and 9,072 a collective inverse certificate. All 972,243 successful classes pass the separate affine checker. 23,085 classes are unresolved by this particular finite sieve. This does not establish convergence of every member of the covered classes without induction over the remaining classes. It also does not establish the density of actual divergent integers. A more general certificate search could cover additional classes.

The `join` command has no fixed depth cap. At level l, search forward up to 2^l and backward up to l. Every finite pair of horizons is eventually included. If a certificate exists, the algorithm terminates; if one does not, it need not terminate. The resource policy is not a proof obstacle: universal termination is a mathematical obligation equivalent to Collatz itself. A finite computation, even over infinite residue classes, cannot justify asserting universal termination. The prior CRT obstruction prevents any fixed pair of horizons from covering all positive integers.

Four adaptive test starts (27, 63, 91, 626331) returned valid joins. The compressed progression and a deliberately altered inverse word were checked. The initial adaptive implementation was inefficient because it raised both horizons together; the final version increases the forward horizon exponentially while increasing inverse depth linearly. No complexity bound is claimed. This is not a world verification record.

## Run

```
python CornfieldLabs_Collatz_Recursive_Closure.py audit
python CornfieldLabs_Collatz_Recursive_Closure.py sieve 12 5
python CornfieldLabs_Collatz_Recursive_Closure.py join 626331
```

Optional `--out NEW.json` on audit or sieve saves results exclusively. The certificate-stream digest fingerprints the deterministic producer output; it is not a signature or a replacement for replay. The source digest and recorded results are included in COLLATZ_RECURSIVE_RESULTS.json. Runtime varies by host. Higher horizons may require substantial computation. The program uses the Python standard library only.
"""

# ========================================================================
# README_COLLATZ_SINGULARITY_EXCLUSION.md
FILES['README_COLLATZ_SINGULARITY_EXCLUSION.md'] = r"""# CornfieldLabs Collatz Omega ∞ — Critical Arithmetic Extinction

Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

**Status: OPEN.** The critical-exponent exceptional set excludes every positive integer, but this does not exclude 3-adic accumulation points of a divergent orbit. General nontrivial positive cycles also remain unexcluded. This extension preserves the distinction between pointwise extinction and limiting extinction. No publication priority is claimed.

## 1. Notation and exact inverse reserve

Let U(x)=(3x+1)/2^a(x) for positive odd integers, where a(x)=v2(3x+1). Put alpha=log2(3). For a backward word b=(b_1,...,b_R) of positive valuations (newest first), write s_j=sum_{i<=j} b_i and q_j=3^j/2^s_j. The chronological word is w=reverse(b). Its affine intercept B(w) is defined in Omega Z. The endpoint residue modulo 3^R is

    r_R(b)=sum_{j=1}^R 3^(j-1) 2^(-s_j) mod 3^R.

This is the classical affine iteration identity in reverse order, related to the Syracuse offsets in Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum of Mathematics, Pi 10 (2022), e12, doi:10.1017/fmp.2022.8. Tao's theorem is an almost-all statement; it is not invoked as pointwise convergence.

If a positive integer y has this residue, successive inverse affine operations (2^b_i y-1)/3 are positive integers. This follows by the congruence induction in Omega Z. All inverse results are odd. When y is odd these are exact accelerated Collatz inverse steps. When y is even, the last chronological step is only an affine step; to obtain a genuine odd endpoint replace y by its odd part and increase the last chronological valuation by v2(y). No assertion that an even integer is an accelerated odd endpoint is made.

For x the inverse starting value, the exact reserve identity in ordinary real arithmetic is

    y=q_R x+(1/3) sum_{j=1}^R q_j.

It follows by expanding the affine maps. All terms are positive for positive x.

## 2. Critical pointwise extinction, even with bounded excess

For C>=0, let A_R(C) be the union of ternary residue cylinders r_R(b) modulo 3^R for words with s_R<=alpha R+C. Put E_C=limsup_R A_R(C). Then

    E_C intersect positive integers = empty.

Proof. Fix a positive integer y. If y belongs to A_R(C), the affine identity yields a positive odd inverse starting value x<2^C y. Suppose membership holds for infinitely many R. There are finitely many such x, so some fixed x occurs at infinitely many lengths. If y is even, let y' be its odd part, t=v2(y), and add t to the last chronological valuation; if y is odd take t=0 and y'=y. Then U^R(x)=y' for infinitely many R with total true valuation <=alpha R+C+t. Two such hits make y' periodic under U. For a positive cycle of period k, summing logs gives its true total valuation S_c-alpha k=sum log2(1+1/(3x_i))>0. Subsequent visits to y' add complete cycles. Their total excess tends to positive infinity, contradicting the fixed bound C+t. This proof applies whether or not nontrivial positive cycles exist. QED.

This is stronger pointwise extinction than Omega Z at its critical slope, not an exclusion of Z's original set E_beta for beta>alpha. The latter has an allowance growing linearly with R. The theorem supplies no uniform bound on the maximum depth as y varies.

## 3. Critical record kernel: a compact exceptional set with no positive points

Call a backward word critical when 2^s_j <= 3^j for every j=1,...,R. Define K_R as its endpoint cylinder union and K=intersection_R K_R in Z_3. These are finite clopen sets at finite R, nested because truncation of the newest-first word preserves the condition. They are nonempty: the all-one word corresponds to -1. They are Haar sparse: the number of words is at most C(floor(alpha R),R), and alpha<8/5. The exponential estimate proved in Omega Z at beta=8/5 shows Haar(K)=0.

For any positive integer y in K_R, its inverse starting value x is a positive integer and every q_j>1 (equality of a positive power of 2 and 3 is impossible). Hence

    y>x+R/3>=1+R/3.

This directly excludes every positive integer from K, without relying on the first theorem. More strongly, the entire residue neighborhood of a positive integer m modulo 3^(3m) is disjoint from K_(3m), and hence from K. This uses the arithmetic inverse criterion, not a claim about the parity of m.

K is nevertheless uncountable: choose the backwards prefix (1,1), followed by arbitrary pairs (1,2) or (2,1). Every prefix is critical because each pair totals 3 and 3/2<alpha; the initial two ones give enough slack for the first 2 of a pair. More explicitly, at an even length 2+2t the sum is 2+3t; at length 3+2t it is at most 4+3t, both < (3/2) times their lengths. Distinct infinite pair choices give distinct 3-adic points: at the first different valuation (1 versus 2), the term at that ternary position differs by a nonzero residue modulo 3, and later terms are divisible by the next power of 3. Thus the compact set K contains an injected binary Cantor family. There is no contradiction between being uncountable, Haar-null and having no positive integer points.

## 4. Every divergent orbit has infinitely many critical records

Suppose the odd orbit x_j=U^j(n) never repeats. Write S_j=sum_{i<j} a_i and P_j=3^j/2^S_j. The exact product formula is

    x_j=n P_j product_{i<j}(1+1/(3x_i)).

For positive integers x, (1+1/(3x))^2 <= (x+1)/x. Since the x_i are distinct, order the j values and bound the product of the decreasing factors (1+1/x_i) by product_{r=1}^j (r+1)/r=j+1. Therefore x_j<=n P_j sqrt(j+1). Among the first N+1 distinct positive values at least one is >=N+1, so

    max_{j<=N} P_j >= sqrt(N+1)/n.

In particular P_j has infinitely many strict upper record times N. At any record, all suffix coefficients P_N/P_(N-r)>1 for 1<=r<=N. Its backwards word is critical, so x_N belongs to K_N and satisfies x_N>n+N/3. Every 3-adic accumulation point of the infinite record subsequence belongs to K, because for any fixed R the record endpoints eventually lie in the closed set K_R. Compactness of Z_3 ensures accumulation points exist. Every such accumulation point is nonpositive or noninteger in ordinary arithmetic. There is also an explicit uniform residue exclusion: for each positive integer m and every record N>=3m, x_N is not congruent to m modulo 3^(3m).

**The attempted universal contradiction fails:** a sequence of positive integers need not have a positive-integer 3-adic accumulation point. This result concerns an infinite record subsequence, not all weak empirical limits or positive time density. It is not a proof of exceptional-set avoidance for actual trajectories. Infinitely many actual records in a fixed orbit remain possible as far as these theorems show.

## 5. Rigorous counterexample to the proposed topological step

Even the weaker critical total set E_0 from section 2 is dense in the ternary units. Given any unit residue y modulo 3^L, choose a positive representative. At each reverse step choose a in {1,...,6} with 2^a y=4 mod 9; this is possible because 2 generates the units mod 9. The predecessor (2^a y-1)/3 is positive, odd, and 1 mod 3, so the process continues for L steps. Let w be the resulting chronological word. Start at -1, apply three a=2 affine steps to reach the positive rational 5/32, then apply w. Call the result z. It is congruent to y modulo 3^L and is a positive rational with denominator a nontrivial power of 2 (odd numerator stays odd under the affine steps). Prepending k all-one affine steps at -1 does not change z. As k grows the mean total valuation tends to 1<alpha, so z belongs to E_0. Thus E_0 is dense in the units despite containing no positive integers. This does not assert that K is dense.

An even simpler concrete warning about accumulation: for each N take n_N=2^(N+1)-1. Its first N exact odd steps have valuation 1 and x_j=3^j 2^(N+1-j)-1. At every j>=b, x_j=-1 mod 3^b. Taking b=floor(N/2) gives arbitrarily long expanding segments approaching the point -1 in K at increasing ternary resolution. These are different positive starting integers, not a single infinite divergent orbit. They disprove any proposed uniform fixed-depth separation based only on positivity and residue information; they do not disprove Collatz.

## 6. The cycle branch

For any positive real affine cycle with positive integer valuations and period k, the product formula gives S-alpha k>0. The multiplier per full period is less than 1, so the forward P_j has only finitely many strict upper records on a positive periodic trajectory. This is why the critical record theorem cannot by itself exclude cycles. The same reserve gives an exact unrestricted finite-window obstruction: if R consecutive backward valuations from a phase y are critical, then y>m+R/3 where m is the minimum cycle state, so R<3(M-m) for maximum M. No full cyclic period is critical. These necessary constraints do not exclude arbitrary cycles with positive excess. The code tests them on positive rational affine cycles, and separately tests integrality via D=2^S-3^k dividing B. The 8 integral words in the finite experiment are repetitions of the fixed point 1, not 8 different cycles. No new global cycle length record or universal cycle exclusion is claimed.

## 7. Agent GI and the proof gap

The original Agent GI file is used unchanged. Native jobs certify one elementary algebra expansion and an abstract conditional closure of both cases; they find logical countermodels to inferring convergence from critical pointwise exclusion alone or to inferring cycle exclusion from a divergence-only obstruction. These countermodels are abstract truth assignments, not actual integer trajectories. The kernel does not formally check the analytic and number-theoretic arguments above. Its reports and four recomputed-hash forgery rejections are recorded. No added universal premise is treated as a proved fact.

To finish Collatz via this route, one needs an independent mechanism excluding the K-accumulation behavior of a single positive divergent orbit, and a separate argument excluding nontrivial positive periodic integer solutions (or a common new theorem implying both). Pointwise exclusion, small Haar measure, and the finite tests alone cannot supply either conclusion. The prior Omega Z condition for all empirical weak limits with beta>alpha remains open.

## 8. Reproduction

All previous research modules remain unchanged. This module imports Omega Z, which imports Lambda, Ramanujan and the actual Agent GI source. All are included in the optional source/evidence bundle. Python standard library only.

```
python CornfieldLabs_Collatz_Singularity_Exclusion.py audit --out my_infinity.json
python CornfieldLabs_Collatz_Singularity_Exclusion.py verify COLLATZ_INFINITY_EVIDENCE.json --pin 3e647eb2f1e06a8e8e36adfbbf6d085a2d7aefca27bf2230657ad97c93903046
```

The audit checks 81,117 critical backward words through R=14, 2,046 distinct Cantor-family prefixes, 984 rational density witnesses, 16,640 actual starting integers, 41,622 strict coefficient records, 66,365 record neighborhood checks, 5,456 varying-seed expanding lift steps, 9,840 cycle candidate words (9,021 with positive denominator), 67,858 cycle phases, and four GI reports plus four tamper tests. The Ramanujan ledger tamper is rejected. Counts overlap; no independence or universal proof is implied. The full deterministic replay passed. Initial execution 5.016 seconds, replay 5.242 seconds on the local runtime. The evidence stores source hashes and exact support counts, not a trusted timestamp or proof of publication priority.
"""

# ========================================================================
# README_COLLATZ_SPECTRAL_CARRY_CLOSURE.md
FILES['README_COLLATZ_SPECTRAL_CARRY_CLOSURE.md'] = r"""# CornfieldLabs Collatz Omega Lambda
## Spectral Carry Closure

Research extension to Collatz Omega Pi and the Ramanujan Protocol. The original files are unchanged. Universal Collatz remains OPEN. This is an exact arithmetic experiment, not a claim of publication priority, a new Collatz verification record, or an autonomous Agent GI run.

### 1. Two representations

For positive odd x define U(x)=(3x+1)/2^a, a=v2(3x+1). Put k(x)=floor(log2(x)), and c(x)=floor(log2(3x+1))-k(x). For x>=1, c is either 1 or 2, and

    k(U(x))-k(x)=c(x)-a.

The preceding Pi result motivates asking whether the leading binary carry forces the trailing valuation. This experiment proves a limitation to any such finite-window inference, and gives an exact digit transport certificate.

### 2. Two-sided valuation cylinder theorem

Let a_0,...,a_(j-1) be arbitrary positive integers, S_j their sum, P_j=3^j, and define B_0=0, B_(j+1)=3 B_j+2^S_j. There is precisely one odd r_j in [1,2^(S_j+1)) realizing the specified valuation word modulo 2^(S_j+1). Every positive start in the class has the form

    n=r_j+2^(S_j+1)t, t>=0,
    U^j(n)=y_j+2*3^j*t,
    2^S_j y_j=3^j r_j+B_j.

Proof by induction: start with r_0=y_0=1 and S_0=0. The next valuation a requires

    v2(3 y_j+1+2*3^(j+1)t)=a.

Writing q=2^a, this is equivalent to

    t = d_j (mod q),
    d_j = (2^(a-1)-(3 y_j+1)/2) * (3^(j+1))^(-1) (mod q),
    0<=d_j<q.

Substitute t=d_j+q*t'. The new endpoints are

    r_(j+1)=r_j+2^(S_j+1)d_j,
    y_(j+1)=(3 y_j+1+2*3^(j+1)d_j)/q.

The new endpoint is positive and odd; the new parameter t' ranges over all nonnegative integers. The odd modular multiplier is invertible, so the choice of d_j is unique. Induction proves the result. An independent checker computes r_j=(2^S_j-B_j)*(3^j)^(-1) mod 2^(S_j+1), using the affine endpoint identity and odd endpoint condition. The valuation cylinder itself is classical (e.g. Tao, Almost all orbits of the Collatz map attain almost bounded values, Proposition 1.9, https://arxiv.org/abs/1909.03562); the presentation here connects it to leading carries and the research protocol.

### 3. Exact leading/trailing factorization

Take a dyadic shell [2^L,2^(L+1)), and split it into 2^h equal leading-mantissa bins of length 2^(L-h). If L>=S_j+h+1, that length is divisible by the cylinder modulus. Every bin contains exactly

    2^(L-h-S_j-1)

members of the cylinder. Conditional on an odd start in any such bin, the exact proportion is 2^(-S_j), independent of its bin. For shorter bins the exact count is floor((hi-1-r)/mod)-floor((lo-1-r)/mod). No random-parity assumption is used.

A stronger statement concerns entire carry words. Choose any u in (1,2) for which 3^i u is not an integer power of two for i=0,...,j, and write b_i=floor(log2(3^i u)). For any fixed finite valuation word, choose a start n in its cylinder with n/2^L approaching u from above as L grows. Such a choice is possible since the cylinder spacing is fixed. The exact affine formula gives

    k(U^i(n)) = L + floor(log2(3^i n/2^L+B_i/2^L))-S_i.

For all sufficiently large L the floor is b_i, since every one of the finitely many strict upper and lower margins remains positive. Hence c(U^i(n))=b_(i+1)-b_i. Every such finite rotation carry word can be realized jointly with *every* finite valuation word. The code constructs n using exact dyadic-rational margins, with no floating-point decisions. This theorem does not establish independence along one infinite integer orbit.

Corollary: no potential V(x)=log2(x)+g(x), where g is bounded on all sufficiently large odd integers, can have a strictly descending iterate of uniformly bounded odd-step horizon H at every sufficiently large odd x. Choose a cylinder with K valuations all equal to 1 (and its start sufficiently large). Throughout this prefix each step expands by more than 3/2. If a descending step of length <=H were always available, chain such steps until the accumulated length exceeds K-H. The endpoint must have V smaller than the start, contradicting the growth of log2(x) by more than (K-H)log2(3/2), which can exceed 2 sup|g|. This covers bounded corrections based on finite leading or trailing digits, but not all possible unbounded potentials or adaptive horizons.

### 4. Infinite-word arithmetic extinction: exact zero-tail criterion

The digit updates give

    (r_j-1)/2 = sum_(i<j) d_i 2^S_i.

The chunks d_i occupy disjoint binary positions of widths a_i. The infinite valuation word is realized by an ordinary positive odd integer if and only if d_i=0 eventually. Necessity: if n realizes all prefixes, r_j is the least positive representative of n mod 2^(S_j+1), and equals n as soon as 2^(S_j+1)>n. Sufficiency: if the digits vanish eventually, r_j stabilizes at a positive integer belonging to every nested cylinder. It therefore follows the entire word. Uniqueness follows since the modulus tends to infinity. In particular, the sum of the digit popcounts must equal the popcount of (n-1)/2 for an actual positive starting integer. Infinite nonzero digits exclude an entire formal trajectory even if every finite prefix is compatible.

An explicit aperiodic expanding family: at each odd-step index j=1,2,4,8,... choose valuation 2 unless it is the actual next valuation of the current least representative endpoint y, in which case choose 3. Else choose 1. At a forced index the extension digit is necessarily nonzero (zero means the endpoint itself realizes that valuation). The infinite word has nonzero digits at all powers of two and cannot be realized by a positive integer. It is not eventually periodic because the gaps between valuations greater than one grow without bound. Its cumulative valuation sum is at most j+2(floor(log2 j)+1), so the coefficient ratio 3^j/2^S_j grows exponentially eventually. This is a constructive exclusion, not a proof that all expanding words have infinitely many nonzero extension digits.

### 5. Cycles: exact lattice intersection

For a positive cycle word of k odd steps, S its total valuation, and B the affine intercept, closure is equivalent to

    n=B/(2^S-3^k),
    n=r+2^(S+1)t=y+2*3^k*t, t>=0 integer.

The second condition gives the exact lattice test

    t=(y-r)/(2^(S+1)-2*3^k).

Both tests are implemented separately. A positive fixed point requires 2^S>3^k. If the cycle is nontrivial, all its odd values are at least 3, so multiplication of the exact step ratios yields 2^S<= (10/3)^k. This bounds the total valuation for each fixed k without any external numerical premise. Enumerating all positive compositions of S with these bounds excludes nontrivial cycles of k<=12 in this audit. The trivial cycle 1 is outside the nontrivial-cycle bound and is checked separately. These small cycle checks are controls, not an improvement on existing much larger exclusions. No general divisibility obstruction for all k is established.

### 6. Run and replay

Place the new Python file beside CornfieldLabs_Ramanujan_Protocol.py (only its standard-library ledger functions are imported). No other modules or packages are required. No original code has been changed.

```sh
python CornfieldLabs_Collatz_Spectral_Carry_Closure.py audit --out COLLATZ_CARRY_EVIDENCE.json
python CornfieldLabs_Collatz_Spectral_Carry_Closure.py verify COLLATZ_CARRY_EVIDENCE.json --pin 3996943338d5a6362ebbece64f2a148f59c1ccf81c17ea9738afa1dcfd895fca
```

The audit refuses to overwrite existing evidence. The pin binds the canonical chained summary, not a signature or independent timestamp. Replay recomputes the deterministic experiment and compares the report. Independent arithmetic routines and direct trajectories cross-check the cylinder and fixed-point formulas. The results file contains actual measured counts and times. An initial smaller experiment was extended with exact rotation-word and zero-tail controls before the final audit; final results only are reported. The population audit verifies each observed cell and all 32,768 odd starts. No autonomous Agent GI invocation, live GitHub testing, or independent external mathematical review was performed.

### 7. Remaining universal problem

The zero-tail theorem turns the positive-integer obstruction into a precise binary-support condition. To close divergence, one must show that every perpetually non-descending aperiodic valuation word has infinitely many nonzero extension digits. To close cycles, one must exclude the positive integer lattice intersections for every nontrivial cycle word. Neither follows from leading-phase equidistribution, from finite shell independence, nor from the fact that most finite cylinders contract. There is no finite-depth cutoff in the mathematical equivalence; the experimental tests necessarily have finite ranges. Collatz remains open.
"""

# ========================================================================
# README_COLLATZ_SPECTRAL_DISCREPANCY.md
FILES['README_COLLATZ_SPECTRAL_DISCREPANCY.md'] = r"""# CornfieldLabs Collatz Omega Chi
## Spectral Discrepancy Extinction

Research extension to Psi, Lambda and the Ramanujan Protocol. Universal Collatz remains OPEN. This development establishes a sharp distributional lower bound and an exact global cyclic divisibility identity. Neither is claimed to establish publication priority or the universal conjecture.

### 1. Definitions and arithmetic drift

For odd positive integers let `U(x)=(3x+1)/2^a`, where `a=v2(3x+1)>=1`. For a trajectory write `a_i` for its valuations and `S_N=sum_{i<N} a_i`. Telescoping gives

    log2(x_N/n) = N log2(3) - S_N + sum_{i<N} log2(1+1/(3x_i)).

If the trajectory is nonperiodic, its states are distinct and tend to infinity (each finite bounded set has only finitely many distinct positive integers). The average correction tends to zero. Since `x_N>=1`,

    limsup S_N/N <= alpha = log2(3).

For a non-descent prefix from `n>=33`, every input and its final state are at least n. Thus `2^S_N <= (100/33)^N < 2^(8N/5)`, using the exact comparison `100^5<256*33^5`. A positive nontrivial cycle has minimum at least 33 because the finite odd seeds 3 through 31 converge to one (the audit checks these). Its mean valuation is likewise strictly below 8/5. The finite rational upper bound `317/200` exceeds alpha by `3^200<2^317`.

For fixed R, divide a trajectory into disjoint blocks of R valuations and let P be their empirical word law. Its expected block sum is S_N/K for N=KR, where K is the number of blocks. In a nonperiodic trajectory the limsup of this mean is at most alpha R. The same bound holds for overlapping blocks as N grows, since the sum of all N overlapping block sums is bounded by R*S_(N+R), with all valuations positive. For a cycle one may sample all starting positions, wrapping cyclically; the block mean is exactly R times the cycle mean. All limits below take the observation length to infinity at fixed R before increasing R.

### 2. Exact reference law

For a valuation word w of length R and sum s, Lambda establishes a unique odd residue class modulo 2^(s+1); its density among odd seeds is 2^(-s). Consequently the reference word law is Q_R(w)=2^(-s), with independent geometric(1/2) coordinates *under this reference law*. This does not imply independence along a fixed orbit. For the block sum under Q,

    Q(S=s)=binom(s-1,R-1)*2^(-s), s>=R.

This geometric law is classical; see Terence Tao, "Almost all orbits of the Collatz map attain almost bounded values", Forum of Mathematics, Pi 10 (2022), e12, https://doi.org/10.1017/fmp.2022.8. Tao's almost-all theorem is not a universal convergence result.

### 3. Sharp block discrepancy theorem

Let 1<beta<2 and suppose a probability law P on valuation words satisfies E_P S <= beta R. For any integer t>R the bounded function f(w)=min(S(w),t)-R has range [0,t-R]. By total variation,

    TV(P,Q_R) >= [E_Q min(S,t)-beta R]/(t-R).

This inequality is sharp after optimizing t. Set deficit d=(2-beta)R. Write q_t=Q(S>t) and h_t=E_Q[(S-R) 1_{S>t}]. Choose an integer t with

    h_t <= d <= h_t+(t-R)Q(S=t).

Such a threshold exists by monotonicity of the tail surplus from R to zero. Remove all Q mass on S>t and a mass e=(d-h_t)/(t-R) from S=t, transferring this mass to the unique all-ones word (sum R). The resulting probability law P* has mean beta R and TV=q_t+e, exactly equal to the preceding lower bound at this t. Thus the minimum over all mean-constrained probability laws is

    L_R(beta)=q_t+(d-h_t)/(t-R).

This is an optimization over probability distributions, not a claim that P* is realized by an actual trajectory. The source uses a threshold recurrence, then checks it independently using binomial probabilities:

    q_t = 2^(-t) sum_{j=0}^{R-1} binom(t,j)
    h_t = R * 2^(-t) sum_{j=0}^{R} binom(t,j).

The latter follows from (s-R)binom(s-1,R-1)=R binom(s-1,R). Both certificate routes use integers and Fraction. Decimal displays are for readability only.

As R increases, the sharp bound tends to 2-beta. Indeed Q has E S=2R and Var S=2R, so taking t=2R gives L_R(beta)>=2-beta-1/sqrt(2R) by Cauchy-Schwarz and E[(S-2R)_+]=E|S-2R|/2. Conversely the mixture (beta-1)Q+(2-beta)delta_(all ones) has mean beta R and TV=(2-beta)(1-2^(-R)). These inequalities prove the limit.

For any nonperiodic positive orbit, at fixed R and any beta>alpha the empirical mean bound holds for all sufficiently long observation prefixes. Hence liminf TV>=L_R(beta). Taking R to infinity, then beta down to alpha, yields

    liminf_{R->infty} liminf_{K->infty} TV(P_{K,R},Q_R) >= 2-log2(3).

At R=4096 the exact rational beta=317/200 gives TV>=0.406417382652... asymptotically. Any nontrivial cycle satisfies L_4096(8/5)=0.391499971494... . These constraints on hypothetical counterexamples do NOT rule them out. Finite high-dimensional empirical TV can be large simply from sparse sampling; do not interchange the limits.

### 4. Challenge to a uniform mixing proof

For every N, choose n=2^(N+1)-1. Its first N odd-map valuations are all one: x_j=3^j*2^(N+1-j)-1 for 0<=j<=N. For R dividing N every block is all ones and its empirical TV is exactly 1-2^(-R). Thus no start-independent finite horizon can force small block discrepancy. This does not rule out orbit-specific asymptotic mixing. A proof of sufficiently small asymptotic discrepancy for all orbits staying above 1 would be sufficient to exclude both cases, but is not established here.

### 5. Global cyclic gcd theorem

For a word w=(a_0,...,a_(k-1)) let S be its sum and

    D=2^S-3^k,
    B_i=sum_{j=0}^{k-1} 3^(k-1-j)*2^(sum_{l<j} a_(i+l mod k)).

When D>0, B_i/D are the formal positive rational cycle values. The rotation relation is

    2^a_i B_(i+1)=3B_i+D.

All B_i are odd and coprime to three. Let g=gcd_i B_i. The rotation relation shows g divides D. Conversely gcd(D,B_0) divides all B_i by induction using that D is odd. Therefore

    g=gcd(D,B_0),   reduced common denominator=D/g.

A positive integer cycle exists for this word iff g=D. In that case all x_i=B_i/D are positive odd integers and the rotation relation proves their exact valuations and transitions. This is equivalent to the conventional affine fixed-point test, not a new stronger global cycle-length bound.

For nonconstant words set h=gcd_i |B_i-B_0|, m=min_i a_i, and delta=gcd_i |a_i-a_0|>0. Then h>0 (if all B equal the rotation relation forces all a equal). Put b_i=B_i/g and d=D/g. The b_i are odd and gcd_i b_i=1. Subtracting two rotation equations gives

    3(b_i-b_j)=2^a_i b_(i+1)-2^a_j b_(j+1).

Every difference is divisible by 2^m, and choosing one minimum valuation and one larger valuation gives a difference with exact 2-adic valuation m. Thus v2(h/g)=m. Modulo h/g all b_i are congruent to b_0, and gcd(b_0,h/g)=1. The rotation equations imply h/g divides 2^a_i-2^a_j. The odd part of h/g therefore divides gcd(2^|a_i-a_j|-1)=2^delta-1. In particular,

    h=2^m*g*q,   q | (2^delta-1), q odd.

For delta=1, q=1, and the exact cycle criterion is h=2^m D. This applies without any nearby-rotation assumption. Constant words are checked with g directly; their rational fixed point is 1/(2^a-3), integral positive only for a=2.

The global certificate derives all B_i using the recurrence; the checker recomputes all numerators independently via direct sums. Compared to Psi's limited local rearrangement rule on oriented words of lengths 1 through 7 over symbols 1..4, this complete test excludes 4,752 additional positive-denominator words. This is an algebraic completeness improvement over the local rule only; all words are finite and include rotations and repeated representations of the same cycle. The seven accepted words are repeated copies of (2), all representing 1. Fresh random larger words are correctness controls, not a universal exclusion.

### 6. Reproduce

Place `CornfieldLabs_Collatz_Spectral_Discrepancy.py` alongside the existing `CornfieldLabs_Ramanujan_Protocol.py`, `CornfieldLabs_Collatz_Spectral_Carry_Closure.py` and `CornfieldLabs_Collatz_Complexity_Contraction.py`. No third-party packages are needed. The original files are unmodified. Agent GI is not invoked; the Ramanujan chain and strict replay functions are used directly.

    python CornfieldLabs_Collatz_Spectral_Discrepancy.py audit --out COLLATZ_CHI_EVIDENCE_NEW.json
    python CornfieldLabs_Collatz_Spectral_Discrepancy.py verify COLLATZ_CHI_EVIDENCE.json --pin 01864b4bc6ba68c0588da3cc658cdad8b50e6e00b5ccc1fe4cc57dad25379b81

See the results text for counts and timings. The hash pin is a consistency check, not a signature or timestamp. A first trial passed; the final audit additionally checks the 15 small odd seeds and 1,024 larger cycle words. Both final and replay runs completed locally. The finite non-descent tests have a 64-step maximum and do not assert universal descent. No external verification bound is needed for the stated 33 minimum. Universal exclusion of high-discrepancy nonperiodic trajectories and nontrivial positive cycles remains OPEN.
"""

# ========================================================================
# README_COLLATZ_SPECTRAL_EQUILIBRIUM.md
FILES['README_COLLATZ_SPECTRAL_EQUILIBRIUM.md'] = r"""# CornfieldLabs Collatz Omega Pi — Spectral Equilibrium

An additive continuation of Arithmetic Rigidity. Two exact constraints on hypothetical nonconvergent trajectories and an improved finite cycle inequality. The universal conjecture remains OPEN. Classical ingredients include logarithmic Collatz bookkeeping, irrational rotations, Weyl's criterion, and rational cycle exclusion; no publication priority or world-record bound is claimed.

## 1. Exact spectral transport

For the accelerated odd map, let x_i be positive odd integers and

    x_(i+1) = (3*x_i+1)/2^a_i,  a_i=v_2(3*x_i+1)>=1.
    theta_i = log_2(x_i) mod 1,
    alpha = log_2(3),
    epsilon_i = log_2(1+1/(3*x_i)).

Then theta_(i+1) = theta_i + alpha + epsilon_i (mod 1). The integer a_i disappears from this coordinate. This is exact, not a stochastic approximation.

An aperiodic positive orbit has distinct states, hence x_i tends to infinity. It has infinitely many odd states because an eventually all-even positive trajectory is impossible. For h a nonzero integer, set z_i=exp(2*pi*i*h*theta_i), lambda=exp(2*pi*i*h*alpha). Then

    z_(i+1)-lambda*z_i = lambda*z_i*(exp(2*pi*i*h*epsilon_i)-1).

For any block beginning at i of length N, summing and rearranging gives

    |(1-lambda) sum_{j=i}^{i+N-1} z_j| <= 2 + 2*pi*|h| sum_{j=i}^{i+N-1} epsilon_j.

The multiplier lambda is not 1, because 3^h cannot equal a power of 2 for nonzero h. Since epsilon_j tends to zero, the average on the right tends to zero after division by N, uniformly in the starting index i: for any eta>0, discard a finite initial segment with errors >eta, whose total contributes O(1/N), and bound all other errors by eta. Weyl's criterion implies that the odd orbit's logarithmic phases are equidistributed on the circle. In fact, for each fixed interval the frequency approaches its length uniformly over starting indices as N grows, by approximating interval indicators above and below by continuous trigonometric polynomials. Thus every interval of positive length must be visited infinitely often, with bounded gaps in the odd index. This excludes aperiodic orbits eventually trapped in any closed proper arc. It does not exclude arbitrary aperiodic orbits. Related Benford literature exists; no originality claim is made for the phase observation.

## 2. A barrier to phase-only descent

Suppose a continuous function V on the circle obeys V(theta(U(x)))<=V(theta(x)) for every sufficiently large positive odd x, where U is the accelerated odd map. For each theta there is a sequence of odd integers tending to infinity whose phases approach theta (round 2^(k+theta) to an odd integer). Their output phases approach theta+alpha. Continuity implies V(theta+alpha)<=V(theta). Iterating the inequality and using the density of the forward irrational rotation orbit shows V is constant. No nonconstant continuous function of this phase alone can be a universally nonincreasing Lyapunov function for the odd map. The phase discarded the valuation a_i. This is an exact obstruction, not a restriction on potentials that also retain integer scale or arithmetic state.

## 3. Sharpening Sigma's distinctness theorem

After an odd shortcut step, x is 2 modulo 3. Halving preserves being coprime to 3, and further odd steps preserve this property. In a nonperiodic trajectory all odd inputs in the subsequent tail therefore lie in the classes 1 and 5 modulo 6 and are at least 5.

For each such distinct x,

    18 log(1+1/(3*x)) <= 6/x < log((x+3)/(x-3)).

The last inequality follows from the positive odd-power series for log((1+t)/(1-t)) at t=3/x. The sorted values in class 5 are bounded below by 5,11,17,..., and in class 1 by 7,13,19,... . The comparison factor (x+3)/(x-3) is decreasing. The products telescope separately. If s1 and s5 are the counts of odd inputs in those classes,

    product(1+1/(3*x))^18 <= (3*s5+1)*(3*s1+2)/2.

Writing s=s1+s5, this implies product <= (3*s+1)^(1/9). With tail start n and shortcut multiplier P_j=3^s_j/2^j, we obtain x_j <= n*P_j*(3*s_j+1)^(1/9). The finite prefix discarded to enter this tail contributes only a constant to the original multiplier.

The entropy argument of Arithmetic Rigidity (README section 2) applies unchanged: s_N/N>=alpha0-o(1), alpha0=log(2)/log(3), follows from x_N>=1 and the new product bound. Its sliding-window count gives liminf log(M_N)/log(N)>=1/H(alpha0), where M_N is the maximum shortcut excursion, and H is binary entropy. The new product bound then yields

    liminf log(max_{j<=N} P_j)/log(N) >= 1/H(alpha0)-1/9
                                                    = 0.9415697475... .

This strengthens the previous 0.8860141919 exponent. It excludes a hypothetical aperiodic orbit with max P_j=O(N^d) for d<0.9415697475... . No upper bound of this type has been proved for all orbits, so the argument is not a universal contradiction.

## 4. Exact rotation-window cycle bound

For any L consecutive odd values x_0,...,x_(L-1) with x_j>=M, define y_j=3^j*x_0/2^(a_0+...+a_(j-1)). Then

    y_j <= x_j <= C*y_j,
    C = 3*M/(3*M-L+1), provided L-1 < 3*M.

Indeed x_j/y_j is a product of j factors 1+1/(3*x_i). The binomial expansion and geometric series show (1+1/(3M))^(L-1)<=C. Now y_j >= M/C, so C*y_j/M>=1. Define f(t)=2^(-{t}), with {t} the fractional part. For any z>=1, 1/z<=f(log_2 z). Thus

    M/x_j <= C*f(log_2(C*x_0/M)+j*alpha).

Set H_L=max_theta (1/L) sum_{j=0}^{L-1} f(theta+j*alpha). Between the L discontinuities in theta all terms decrease, so the maximum occurs at one of the L phases theta=-k*alpha, k=0,...,L-1. At those phases every term is exactly rational: f((j-k)*alpha)=2^floor(log_2(3^(j-k)))/3^(j-k). The code computes the maximum with exact fractions and a sliding sum, then checks it using an independent forward/backward normalized-mantissa recurrence and integer common denominators. It rounds the upper bound upward to twelve decimal places; only that rational bound enters the cycle certificate. Uniform distribution of the irrational rotation (or the usual uniform convergence of rotation averages for Riemann-integrable functions) implies H_L tends to integral_0^1 2^(-t) dt=1/(2*ln 2).

The window inequality is

    (M/L) sum_{j=0}^{L-1} 1/x_j <= C*H_L.

For a positive cycle with o odd inputs and p shortcut steps, average this inequality over the o cyclic starting points (wrap around even if L>o). The exact product identity is p*ln(2)-o*ln(3)=sum_{odd x} ln(1+1/(3*x)). Therefore

    ln(3)/ln(2) < p/o < (ln(3)+C*H_L/(3*M))/ln(2).

At L=1024, H_L <= 0.721960365749. Compared with Sigma's prior interval, the large-M width coefficient in the logarithmic numerator decreases from (1+log_2(3))/9 = 0.287218... to approximately 0.240653..., about a 16% reduction. The finite lower period bound depends discretely on Farey neighbors: for the freshly verified minimum M=1000001, odd steps increase from 2966 to 3631, total shortcut steps from 4701 to 5755. For M=2^71 the tightened interval still yields the same 72057431991 odd and 114208327604 total shortcut steps as Sigma. This does not improve the latter period bound and is not a record. The M=2^71 premise is from David Barina's published 2025 verification below 2^71, DOI 10.1007/s11227-025-07337-0; the experiment does not rerun it.

## 5. Why this is not a proof

The all-odd shortcut prefixes starting at n=2^k-1 obey x_j=3^j*2^(k-j)-1 for j<k, growing for k steps. They can be arbitrarily long and also obey the rotation-window constraint, because the spectral coordinate omits powers of two. Thus spectral equidistribution by itself does not guarantee descent. A universal proof needs a further arithmetic constraint coupling the real phase to the integer valuations a_i, or another method that excludes both arbitrary divergence and every remaining cycle. The analysis does not supply this missing theorem.

## 6. Reproduction

Keep this script beside the original Ramanujan Protocol and Arithmetic Rigidity scripts. No external Python packages. The exact audit used seed 20261202, 512 random 192-bit-start odd orbit windows, 768 distinct odd-product tests, ten explicit expanding prefix controls, and fresh first descent through one million. Two cycle certificates and eight corrupted-certificate rejections are recorded. The verifier reruns the deterministic audit and checks the Ramanujan chain pin. This is replay, not a separate implementation of the whole theorem; the rotation maximum itself has a different exact checker. Agent GI and the SAT engines are not invoked. Existing files were not modified.

```
python CornfieldLabs_Collatz_Spectral_Equilibrium.py audit --out NEW_PI_EVIDENCE.json
python CornfieldLabs_Collatz_Spectral_Equilibrium.py verify COLLATZ_SPECTRAL_EQUILIBRIUM_EVIDENCE.json --pin d10abd12ae6ef7d8c3d1cb42290bcfd05fd1e12a1da64cd6562cac6bf04a8d2c
```

The supplied evidence and results are finite. The mathematical arguments specify their own universal domains and do not depend on the computational audit window cap. A hash pin records integrity, not independent authorship or a proof of the entire conjecture.
"""

# ========================================================================
# README_COLLATZ_SPECTRAL_MEMORY_COLLAPSE.md
FILES['README_COLLATZ_SPECTRAL_MEMORY_COLLAPSE.md'] = r"""# CornfieldLabs Collatz Omega — Spectral Memory Collapse

**Research status: OPEN.** This extension proves a finite arithmetic packing inequality and derives necessary restrictions on nonperiodic trajectories and nontrivial cycles. It does not establish the universal occurrence of the good suffix endpoints from Adaptive Equilibrium. No claim of publication priority is made.

## 1. Exact interval packing

Use the accelerated odd map U(x)=(3x+1)/2^a, a=v2(3x+1). Let x_0,...,x_N be distinct positive odd integers on one trajectory, a_0,...,a_(N-1) their valuations, S_N=sum a_i, and W=max x_i-min x_i. For integers 1<=R<=N and L>=R, put K=N-R+1. Then

    max(0, K-floor(R*S_N/(L+1)))
        <= binom(L,R) * (floor(W/3^R)+1).                 (1)

Proof: For a length-R valuation word w with total S and affine intercept B(w), an actual endpoint y satisfies

    2^S y = 3^R x + B(w),
    y = 2^(-S) B(w) mod 3^R.

There are exactly binom(L,R) positive integer words of length R with S<=L, by summing the composition counts binom(s-1,R-1). Hence all endpoints of such windows are contained in at most binom(L,R) residue classes modulo 3^R. Each class contains at most floor(W/3^R)+1 distinct integers in the interval of width W. The sum of valuations over all K sliding windows is at most R*S_N, because each valuation occurs at most R times. Therefore at most floor(R*S_N/(L+1)) windows have sum greater than L. Distinctness of endpoints proves (1). QED.

No assumption about independence, density, regularity or a fixed upper traversal horizon is used. This is a statement about finite portions of actual trajectories, not an assertion that every symbolic infinite word is realizable.

## 2. Asymptotic packing of an aperiodic trajectory

A positive nonperiodic orbit has distinct states and x_i -> infinity. Write alpha=log_2 3. The product identity implies

    S_N = N*alpha + log_2(x_0/x_N)
          + sum_(i<N) log_2(1+1/(3*x_i)).

The last sum is o(N) by Cesaro averaging, and log_2(x_0/x_N)<=log_2 x_0. Thus limsup S_N/N<=alpha. For beta>alpha close enough to alpha, use L=floor(beta R) in (1). With

    f(beta)=beta ln(beta)-(beta-1)ln(beta-1),

we have binom(L,R)<=exp(R*f(beta)): the coefficient estimate binom(L,R)<= (1+t)^L/t^R with t=1/(beta-1) proves the claim.

For a subsequence with W_N bounded by a fixed power of N, choose R=ceil(log_3(W_N+1)). Then R=O(log N), R<=N eventually, and 3^R>W_N. Because beta>alpha, the left side of (1) is at least c_beta*N for sufficiently large N, for some c_beta>0. Its right side is at most exp(R*f(beta)) <= exp(f(beta))*(W_N+1)^(f(beta)/ln 3). Therefore on this subsequence W_N+1>=c'_beta*N^(ln 3/f(beta)). If the full liminf exponent were smaller than ln 3/f(beta), such a polynomially bounded subsequence would contradict this inequality. Finally take beta down to alpha. We obtain

    liminf_(N->infinity) ln(W_N+1)/ln N >= kappa,
    kappa = ln(3)/f(alpha) = 1.0526808586079717... .       (2)

The growth exponent agrees with the earlier Arithmetic Rigidity exponent for maximum excursion. The exact interval form (1) is translation-independent, and also admits the cyclic variant below. It is not claimed as a new literature record.

## 3. Memory transport: necessary normalized bursts

The Adaptive Equilibrium notation gives P_j=3^j/2^S_j, P_0=1, and

    x_j=P_j*(n+(1/3)*sum_(i=0)^(j-1) 1/P_i).

For gamma>=0 define a normalized relative reserve

    C_N(gamma) = max_(0<=i<=j<=N)
        (P_j/P_i)*((i+1)/(j+1))^gamma.

For each j<=N,

    x_j <= C_N(gamma)*(j+1)^gamma *
        (n+(1/3)*sum_(i=0)^(j-1) (i+1)^(-gamma)).         (3)

This follows by bounding every summand in the exact memory identity, including the starting term (i=0). Integral comparison bounds the maximum right side by O_n,gamma(C_N(gamma)*N^max(1,gamma)*log(N+1)); the logarithm is needed only at gamma=1. Combining (2) and (3), any nonperiodic positive trajectory must satisfy

    liminf_(N->infinity) ln C_N(gamma)/ln N
       >= max(0,kappa-max(1,gamma)).                     (4)

In particular, for gamma=1 the lower exponent is kappa-1=0.0526808586079717... . It is impossible for any divergent orbit to have uniformly bounded normalized relative reserve C_N(gamma) for 0<=gamma<kappa. A fortiori, a two-sided power-law comparison P_j between c*(j+1)^gamma and C*(j+1)^gamma in that range is impossible. This excludes a whole regular-growth regime, not all high-burst trajectories.

For gamma=1 the finite upper bound used in the program is

    x_j <= C_j(1)*(j+1)*(n+H_j/3),
    H_j=sum_(i=1)^j 1/i,

where H here is the ordinary harmonic number, NOT the previous suffix envelope. The relative reserve can be evaluated in one pass by tracking the minimum of P_i/(i+1) and the largest subsequent ratio to that minimum. The audit checks against brute pairwise computation at selected depths.

If the orbit is eventually periodic, its per-period coefficient product is strictly less than one, by the positive affine intercept. Every relative multiplier P_j/P_i, i<=j, is then bounded by a constant: decompose the periodic portion into full periods and at most two partial periods, and absorb the finite preperiod. Hence C_N(1) is bounded. Conversely bounded C_N(1) rules out aperiodicity by (4). Thus eventual periodicity is equivalent to bounded normalized relative reserve. This does not distinguish the trivial cycle from hypothetical nontrivial cycles.

## 4. Cycle span obstruction

Let a primitive positive odd integer cycle have k distinct states, total valuation S and span W. For a nontrivial cycle, its minimum m>=33, since the odd numbers 3 through 31 reach 1 (verified by exact trajectories in the audit). The product identity around the cycle gives

    S/k = alpha + (1/k)*sum_i log_2(1+1/(3*x_i))
        <= log_2(100/33) < 8/5.

The strict inequality follows from 100^5 < 256*33^5. Consider k cyclic length-R windows, one ending at each state. Their total valuation is exactly R*S even if R>k, because windows wrap cyclically. The proof of (1) now gives, for EVERY R>=1,

    max(0,k-floor(R*S/(L+1)))
       <= binom(L,R)*(floor(W/3^R)+1).                   (5)

Set L=floor(13*R/8). Then fewer than (64/65)*k windows can exceed L. Consequently

    k/65 <= binom(floor(13*R/8),R)*(floor(W/3^R)+1).

For b=74/25=2.96, the coefficient estimate at t=8/5 gives binom(floor(13*R/8),R)<b^R. The base inequality is verified exactly by (13/5)^13*(5/8)^8 < (74/25)^8. Since W>=1, choose R=ceil(log_3(W+1)). Thus k/65 <= b*(W+1)^(ln b/ln 3), and

    W+1 >= (k/(65*b))^(ln 3/ln b),
    ln 3/ln b = 1.0123692896011804... .                  (6)

This necessary span constraint excludes cycles of any length that are too tightly packed in ordinary arithmetic. Its constants are conservative; it does not exclude general cycles with large span, nor improve the established numerical period lower bounds.

The audit also verifies (5) on formal positive rational cycles after scaling all states by their common denominator d. Then 2^a z'=3z+d, so the endpoint class becomes d*2^(-S)B(w) mod 3^R. This tests the packing argument on many exact cyclic examples without treating rational cycles as integer counterexamples. Counts are valuation-word counts, not distinct cycles modulo rotation.

## 5. What Agent GI checked

Three jobs run through the supplied, unchanged Agent GI source: a cleared-denominator polynomial identity for memory transport; an abstract logical challenge to the claim that necessary burst/span conditions imply convergence; and a conditional proof given the missing exclusions. These returned PROVED, DISPROVED, PROVED respectively; all three altered reports were rejected. The negative result is a logical countermodel, not a Collatz counterexample. The kernel does not formally prove the asymptotic arguments above; the ordinary mathematical proofs are given explicitly in this README.

## 6. Reproduction

In the complete bundle directory, with Python 3 and no third-party dependencies:

    python CornfieldLabs_Collatz_Spectral_Memory_Collapse.py audit --out new.json
    python CornfieldLabs_Collatz_Spectral_Memory_Collapse.py verify COLLATZ_MEMORY_COLLAPSE_EVIDENCE.json --pin 2ba466395f08b039933f32dbe1e8dcfa052204e7dfad870390171f196f09ead4

The audit used 1,280 positive starts (including 256 seeded 128-bit integers), 122,880 online memory steps on those starts, 3,840 brute reserve checks, 192 extra actual segments with prescribed valuations, 7,469 total integer interval checks, 5,460 candidate valuation words, and 20,960 cyclic interval checks. One primitive integral word was found, the trivial valuation-two cycle. Exact integers and fractions govern certificate decisions; floating-point logarithms are only used to display exponents. An altered hash-chain entry was rejected; a fresh deterministic replay reproduced the pinned evidence. Replay is not independent authorship or a proof of all infinite cases.

## 7. The remaining gap

The new theorem places a lower bound on necessary growth of relative arithmetic reserves. It does not supply a universal upper bound contradicting it. Similarly, cycle span constraints do not exclude arbitrary large spans. The original suffix envelope collapse (or an independent sufficient contraction theorem) remains an open obligation. No limits in the theorem or software are being used to prevent a proof claim; a universal mathematical argument is not available here. Prior source files are unchanged. This is a scoped research extension, not a universal Collatz proof.
"""

# ========================================================================
# critical_mass_replay.log
FILES['critical_mass_replay.log'] = r"""DETERMINISTIC REPLAY PASS
OPEN {'starts': 1048575, 'memoized_operations': 1763304, 'prefix_operations': 18874370, 'parity_bijection_checks': 32766}
j starts high_peak high_upper no_descent critical_rotation_lower 16j_high_low
1 2 0 1 1 1 [0, 0]
2 4 0 2 1 1 [0, 0]
3 8 1 4 2 1 [0, 0]
4 16 1 8 3 1 [1, 1]
5 32 2 16 4 1 [0, 0]
6 64 1 16 8 3 [0, 0]
7 128 3 32 13 3 [0, 0]
8 256 10 64 19 4 [0, 0]
9 512 20 128 38 10 [0, 0]
10 1024 46 256 64 12 [0, 0]
11 2048 27 256 128 30 [0, 0]
12 4096 66 512 226 42 [0, 0]
13 8192 160 1024 367 55 [0, 0]
14 16384 327 2048 734 143 [0, 0]
15 32768 767 4096 1295 201 [0, 0]
16 65536 505 4096 2114 273 [0, 0]
17 131072 1235 8192 4228 728 [0, 1]
18 262144 2602 16384 7495 1032 [0, 1]
19 524288 5679 32768 14990 2652 [5, 0]
GI {'split_mass_closure': 'PROVED', 'high_mass_alone_not_enough': 'DISPROVED', 'non_descent_not_all_survivors': 'DISPROVED'}
seconds 17.28671852200023
"""

# ========================================================================
# final_harvest_replay.log
FILES['final_harvest_replay.log'] = r"""DETERMINISTIC REPLAY PASS
{
  "status": "OPEN",
  "verified_starting_range": [
    1,
    8388607
  ],
  "counts": {
    "starting_integers": 8388607,
    "memoized_shortcut_operations": 14150402,
    "independent_stopping_time_replays": 32766,
    "independent_parity_words": 32766,
    "distinct_reverse_states_of_5": 15745,
    "native_GI_reports": 4
  },
  "necessary_time_budget_asymptotic": {
    "p": 0.7310180516711582,
    "linear_coefficient": 2.158636199249026,
    "log2_correction_coefficient": 0.5494193889181562
  },
  "finite_partial_mass_upper_dyadic": {
    "17/8": "35949711/262144",
    "3": "7425909/65536",
    "4": "688195/8192",
    "8": "214037/16384",
    "16": "65739/262144",
    "32": "0"
  }
}
j, starts, max_time, survivors at 17j/8, 4j, 8j, 16j, 32j
1 2 5 1 1 0 0 0
2 4 11 2 1 0 0 0
3 8 13 6 1 0 0 0
4 16 70 11 2 2 2 0
5 32 71 24 9 6 0 0
6 64 75 52 21 17 0 0
7 128 81 106 57 37 0 0
8 256 91 215 125 62 0 0
9 512 113 438 252 118 0 0
10 1024 115 919 527 194 0 0
11 2048 150 1846 1104 309 0 0
12 4096 165 3739 2257 540 0 0
13 8192 174 7696 4595 844 0 0
14 16384 194 15426 9366 1509 0 0
15 32768 214 31229 18910 2517 0 0
16 65536 223 62254 38421 4481 0 0
17 131072 278 126392 78975 8743 1 0
18 262144 295 253024 162477 15411 1 0
19 524288 329 507740 327795 29354 5 0
20 1048576 349 1024749 663054 53733 16 0
21 2097152 374 2051561 1332807 103160 17 0
22 4194304 416 4117161 2682250 194708 41 0
GI {'critical_mass_closure': 'PROVED', 'finite_shells_do_not_certify_tail': 'DISPROVED', 'local_inverse_contraction_obstruction': 'PROVED', 'counterexample_population_conditional': 'PROVED'}
archived architectures 20
seconds 5.428194275000351
"""

# ========================================================================
# REFERENCES_AND_SOURCES.md
FILES['REFERENCES_AND_SOURCES.md'] = r"""# CornfieldLabs Collatz Omega XXI — References and Sources

Robert W. Jones | CornfieldLabs LLC | December 2026

The following bibliography consolidates references cited in the historical Collatz research notes. External results retain their original authorship. The historical notes are preserved unchanged; no comprehensive priority search or independent mathematical re-audit is claimed.

## Mathematical literature and background

1. I. Krasikov and J. C. Lagarias, *Bounds for the 3x+1 Problem Using Difference Inequalities*, Acta Arithmetica 109 (2003), 237–258. https://arxiv.org/abs/math/0205002 ; https://websites.umich.edu/lagarias/doc/krasikov.pdf . Fixed-target inverse population lower bound; used by modules 18–21.
2. Terence Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum of Mathematics, Pi 10 (2022), e12. https://doi.org/10.1017/fmp.2022.8 ; https://arxiv.org/abs/1909.03562 . Valuation cylinders, Syracuse offsets and almost-all behavior; not a universal proof.
3. Kenneth M. Monks, *The sufficiency of arithmetic progressions for the 3x+1 conjecture*, Proceedings of the American Mathematical Society 134 (2006), 2861–2872. https://monks.scranton.edu/content/pubs/SufficiencyRev4.pdf . Related to module 18. Bibliographic correction: the historical module 18 README misidentifies the author initials and journal; its bytes remain unchanged.
4. David Barina, *Improved verification limit for the convergence of the Collatz conjecture* (2025). https://doi.org/10.1007/s11227-025-07337-0 . External numerical verification context, not reproduced in this bundle.
5. Jean Berstel, *The origins of combinatorics on words* (2007). https://igm.univ-mlv.fr/~berstel/Articles/2007Origins.pdf . Word complexity background.
6. Polson and Sokolov, *On the Collatz Conjecture: Martingales, Momentum and Continued Fractions*. https://vsokolov.org/books/collatz/results.html . Reference-model martingales; not a pointwise integer-orbit theorem.
7. J. C. Lagarias, *The 3x+1 problem and its generalizations*, American Mathematical Monthly 92 (1985), 3–23. Background for parity-vector methods.
8. Wolfram MathWorld, *Collatz Stopping Time*. https://mathworld.wolfram.com/CollatzStoppingTime.html . Background definitions.
9. Research Station, *A subspace criterion and factor-complexity barrier for Collatz parity words*. https://rstation.ai/r/collatz/posts/6 . Historical related discussion, not a proof dependency.
10. Research Station, *Closed-Form Rearrangement Brackets, Dual Simplex Extrema, Stern–Brocot Parent Determinants, and Single-Transposition Exclusions for Collatz Cycles*. https://rstation.ai/problems/collatz/papers/4 . Historical related discussion, not a proof dependency.

## Original source lineage and reproducibility

The original 20-module Final Harvest archive and the subsequent Critical Mass Extinction archive are the source of the 85 historical files embedded in this distribution. Agent GI (including GI 13 extensions) and the Ramanujan Protocol are preserved as supporting sources, not counted among the 21 Collatz architectures. The full Ramanujan SAT workflow requires additional non-Collatz engines not included here; its ledger utilities are included and used by the Collatz modules.

Historical source archive names:
- CornfieldLabs_Collatz_Omega_XX_The_Final_Harvest_Bundle.zip
- CornfieldLabs_Collatz_Critical_Mass_Extinction_Bundle.zip

### Architecture index (development order)

1. `CornfieldLabs_Collatz_Omega.py` — `README_COLLATZ_OMEGA.md`
2. `CornfieldLabs_Collatz_Persistent_Descent.py` — `README_COLLATZ_PERSISTENT_DESCENT.md`
3. `CornfieldLabs_Collatz_Collective_Convergence.py` — `README_COLLATZ_COLLECTIVE_CONVERGENCE.md`
4. `CornfieldLabs_Collatz_Recursive_Closure.py` — `README_COLLATZ_RECURSIVE_CLOSURE.md`
5. `CornfieldLabs_Collatz_Arithmetic_Extinction.py` — `README_COLLATZ_ARITHMETIC_EXTINCTION.md`
6. `CornfieldLabs_Collatz_Arithmetic_Rigidity.py` — `README_COLLATZ_ARITHMETIC_RIGIDITY.md`
7. `CornfieldLabs_Collatz_Spectral_Equilibrium.py` — `README_COLLATZ_SPECTRAL_EQUILIBRIUM.md`
8. `CornfieldLabs_Collatz_Spectral_Carry_Closure.py` — `README_COLLATZ_SPECTRAL_CARRY_CLOSURE.md`
9. `CornfieldLabs_Collatz_Binary_Extinction.py` — `README_COLLATZ_BINARY_EXTINCTION.md`
10. `CornfieldLabs_Collatz_Complexity_Contraction.py` — `README_COLLATZ_COMPLEXITY_CONTRACTION.md`
11. `CornfieldLabs_Collatz_Spectral_Discrepancy.py` — `README_COLLATZ_SPECTRAL_DISCREPANCY.md`
12. `CornfieldLabs_Collatz_Arithmetic_Transport.py` — `README_COLLATZ_ARITHMETIC_TRANSPORT.md`
13. `CornfieldLabs_Collatz_Singularity_Exclusion.py` — `README_COLLATZ_SINGULARITY_EXCLUSION.md`
14. `CornfieldLabs_Collatz_Dual_Arithmetic_Closure.py` — `README_COLLATZ_DUAL_ARITHMETIC_CLOSURE.md`
15. `CornfieldLabs_Collatz_Adaptive_Equilibrium.py` — `README_COLLATZ_ADAPTIVE_EQUILIBRIUM.md`
16. `CornfieldLabs_Collatz_Spectral_Memory_Collapse.py` — `README_COLLATZ_SPECTRAL_MEMORY_COLLAPSE.md`
17. `CornfieldLabs_Collatz_Arithmetic_Burst_Extinction.py` — `README_COLLATZ_ARITHMETIC_BURST_EXTINCTION.md`
18. `CornfieldLabs_Collatz_Inverse_Basin_Completion.py` — `README_COLLATZ_INVERSE_BASIN_COMPLETION.md`
19. `CornfieldLabs_Collatz_Population_Collapse.py` — `README_COLLATZ_POPULATION_COLLAPSE.md`
20. `CornfieldLabs_Collatz_Final_Harvest.py` — `README_COLLATZ_FINAL_HARVEST.md`
21. `CornfieldLabs_Collatz_Critical_Mass_Extinction.py` — `README_COLLATZ_CRITICAL_MASS_EXTINCTION.md`

### SHA-256 of original source, evidence and documentation files

```text
7d46b606eb47264332bc2121afb3b1bcc7ae2eef602531a38e41882965c96966  COLLATZ_ADAPTIVE_EVIDENCE.json
a33e56ae4aa1001c3fb208c04bca16862edfe2f228b01f8df817c0d52b66719a  COLLATZ_ADAPTIVE_RESULTS.txt
7dd79056adc8cf2943b29ad682e9c47cf2ba40d7fdd88f1670ee4c0f35a59c91  COLLATZ_BASIN_EVIDENCE.json
e0ad029b65977d8226657abd3d229af60a261ddcf49b85c245b0f64737540d3e  COLLATZ_BASIN_RESULTS.txt
ce7c1402904036d545edced1825eecd7763f5e3e0d462f3949a552f6cd5034c6  COLLATZ_BURST_EVIDENCE.json
9469fb3597ed29c1936d8a7041290868ba6488d10620cd7d9177f60491d7f04c  COLLATZ_BURST_RESULTS.txt
1f3055e26cb228596c157246037e4f634297991b478d0cdce184d9d269a88202  COLLATZ_CARRY_EVIDENCE.json
4e0eecb55e358fbfe710f74d5b2a3bb1527c0a6c4bfc91ddff8304f27fb337b8  COLLATZ_CARRY_RESULTS.txt
9e17f367695fb839f3ad086bfda9a3632cc902b1a6c0c145e78d96ff768cf113  COLLATZ_CHI_EVIDENCE.json
ca0998269023a7c27600b0a0f59abf4e750131d3873c96f85012b47ccc9c60d6  COLLATZ_CHI_RESULTS.txt
c944de36c670770122ee2775173456cd4b51bc8ba7537308cb66788f3432c20e  COLLATZ_COLLECTIVE_EVIDENCE.json
3bc41d9820216bb2580f4a4a4faec80de3ef419a4bfc2431ddc6d1237f98332f  COLLATZ_COLLECTIVE_RESULTS.txt
7a002f751081072eca3a74e807a263b1ce4e2c9d6658f4b7e05efc9694dd3ac0  COLLATZ_CRITICAL_MASS_EVIDENCE.json
d60a703e1aa8b0acbf1c56f0a89912a07946d5341dc6b0f6e90cafd874a9405e  COLLATZ_CRITICAL_MASS_RESULTS.txt
340b2b1512eab4d0ceba856964f6c0783afcd32ee696b8e84dcf03ce0379fdbe  COLLATZ_DUAL_EVIDENCE.json
1a7669d3faa5676425ba4984d38afb4fcf33591c2c5f72841c1cce353cd31f14  COLLATZ_DUAL_RESULTS.txt
4f2724542f5583713e0a14b6bc6149e8c5dca9a4fb2522445e025761f0a3dcc6  COLLATZ_EXTINCTION_DELTA_EVIDENCE.json
02eeaf05a65da40a36552b95a73e2c6736bfe33299146ce651c6ce9eecbac1d9  COLLATZ_FINAL_HARVEST_EVIDENCE.json
6a715b082c1d0952bee3f91170e09117c4aacbf85bca1ab79482ff6f85cc5988  COLLATZ_FINAL_HARVEST_RESULTS.txt
ebb52930cb0e3636276d48169b49b8d2ba03f534a1f8c1e5633cceb2280e9330  COLLATZ_INFINITY_EVIDENCE.json
9ab62788dcd35d9ed98c591b06e2ed8034e744562448962aa96ccf798a7655a2  COLLATZ_INFINITY_RESULTS.txt
f63ea29112aace1434860fa96b3a0d9cb63a2dd4a4712111717870e3341bd54a  COLLATZ_MEMORY_COLLAPSE_EVIDENCE.json
608c0d8654d3029b579c3ba094d6cc0ff46f9b78938c2f03b4493737eb366658  COLLATZ_MEMORY_COLLAPSE_RESULTS.txt
ce35b4a5d68f588a52c410ca35f543a4dd7346722a0113732ab819efd1d8accc  COLLATZ_OMEGA_EVIDENCE.json
9cf480ecd7e03c0dfcf07c778c2420a9184a4bf253ecd394db94ce02ee6b5155  COLLATZ_OMEGA_RESULTS.txt
74a8fc812b3b933f5e1b456cd25b9e35bc109e9c7c845d46f5ec9376a6aa32a8  COLLATZ_PERSISTENT_EVIDENCE.json
fe806c439effebae33eb78c987f6981ad5f4e1e8b79462a95bd149f912b3a52e  COLLATZ_PERSISTENT_RESULTS.txt
9c918c63503224c50da556365af75cb1b014a6bb4e97f568eb7ce59af0b94c42  COLLATZ_POPULATION_EVIDENCE.json
bd4de4ea17f105a9720a613e988e1d823f0bfd7bb81b473c1fc36e20e617ff9f  COLLATZ_POPULATION_RESULTS.txt
dc1eb6e88dd9d7da26d266d54c59513cfdeb056d9c28242808a172e9e4ef20de  COLLATZ_PSI_EVIDENCE.json
e3496f0252150f7a65bdc7f6150ea22f90e312df2daec36b527b51e9370a4c3d  COLLATZ_PSI_RESULTS.txt
d0db73956b3fdbb6bc9b1f267a79d4f5cbc715a192f5b3cb058c06e4f0814621  COLLATZ_RECURSIVE_RESULTS.json
957a476aca043ab113afa7c3be11bb6de4934206199dcc670cb0038724dca7f2  COLLATZ_RIGIDITY_EVIDENCE.json
6d90005f44aedd109968ccd2e2f517bd9b9d6a94bc1666a9ae15a6050c873760  COLLATZ_SPECTRAL_EQUILIBRIUM_EVIDENCE.json
0f56dca9dc1ebc52f5a70925120fbc32f8af3c0a7e4b4aa799855adf7aa0afd5  COLLATZ_SPECTRAL_EQUILIBRIUM_RESULTS.txt
ce4520792ddc2d160e3c67d99e33a267f04fb74e4058245a241a8b14dfe12460  COLLATZ_THETA_EVIDENCE.json
ad15e55ca70311100d6c63e90f5f1e04aff68b2c44b6e9b94cc3cb8c691a6583  COLLATZ_THETA_RESULTS.txt
efefc310a9dcbe610b7ef12968fe621b7585a5da74e60adaa4e7cf606def7c66  COLLATZ_Z_EVIDENCE.json
28d918dc7d91151520471c8245f0c37fddc522d4396eddc737dc9b20692a452a  COLLATZ_Z_RESULTS.txt
43548aeb8e79850c5edab7458a37812d25e2a02ee02df077424798f5bb9f888b  CornfieldLabs_Collatz_Adaptive_Equilibrium.py
14b1d1db4df9b2db980ab38be3982079d6fb0c4df7edf5c183719dc31fc7cd24  CornfieldLabs_Collatz_Arithmetic_Burst_Extinction.py
26e420ef0f86447a4541f517a94a018819b95b53ae3b32bc008717b1f56dbcf9  CornfieldLabs_Collatz_Arithmetic_Extinction.py
ef26abeb9a9985ecd2b10edf58c604554ececdbe2add7dac5d717a627f33e854  CornfieldLabs_Collatz_Arithmetic_Rigidity.py
38f6dbc3e7cf36bc73451c1eb0e55130a6f7401cee20b045a0d776180ed8330e  CornfieldLabs_Collatz_Arithmetic_Transport.py
b28c490e554262c4bd68e2aa0f5cc92e62d0da99e47cd1ebf15497ed0a39c47b  CornfieldLabs_Collatz_Binary_Extinction.py
1e0f2535f108c8e3a10545aa02e251656127d6290e6b83d26358703c92f6f329  CornfieldLabs_Collatz_Collective_Convergence.py
833fdd41db0dad3c61e1fc0aceade22d9c6bb2d9113a8ac9d8b2739851ea5380  CornfieldLabs_Collatz_Complexity_Contraction.py
d84c96f83e66ea4045b6c1e0eb58561d0b8d3a86a0b0cc86708e0805bd472658  CornfieldLabs_Collatz_Critical_Mass_Extinction.py
eb3f59e03be7d48ef490a747b4ef175427f80f4464cb797fff9c1f875ed93cc6  CornfieldLabs_Collatz_Dual_Arithmetic_Closure.py
592d33828f82bbde373b10dc9f420e7cdf6166284c76187be252fcb963590850  CornfieldLabs_Collatz_Final_Harvest.py
c9085a17ea9286d35198696afb267c2563f297236d64ee280eaad12606bcd8eb  CornfieldLabs_Collatz_Inverse_Basin_Completion.py
7b6e582d503c4763bffdecf056bd33b892f8a41f233ae86273115a43d0754ebe  CornfieldLabs_Collatz_Omega.py
929394d79caf76652a9c2f5898ba88416ce021d0a37f3ec9064fe217276ebdcc  CornfieldLabs_Collatz_Persistent_Descent.py
3f925beb5b6cc0c7c5197066d9e65b9443fe542ef047d5cca8875bc8024c5232  CornfieldLabs_Collatz_Population_Collapse.py
f26d3b8b37a9e75285a1e152d6a669f900f52b1e0233d13a905fb20581725899  CornfieldLabs_Collatz_Recursive_Closure.py
7ff560950dc8eff3692fd843bd0a1e02b2bf59c973de44b84efc1c51cc96e29b  CornfieldLabs_Collatz_Singularity_Exclusion.py
571d84fbea440bfc92ad2db942e7ab9d8d2a544d88a22c2151062188b5510029  CornfieldLabs_Collatz_Spectral_Carry_Closure.py
7c5bc9f0f536efbc132662bf1efd6f419a41cc3acbfbef027175ca9c5e902d71  CornfieldLabs_Collatz_Spectral_Discrepancy.py
68d0590146c017f141b42d6ecd6fef222c24f7f7682e65e5cdcd68ea7ff13535  CornfieldLabs_Collatz_Spectral_Equilibrium.py
9ff1d47ef2b8a637e7e08e48863ec190d54c6ec2590f44eeb6cfb0dd57fe311d  CornfieldLabs_Collatz_Spectral_Memory_Collapse.py
c7b4ab96aec44b17946a09d80f23a3cb2a4a85e7689daee8babdc1c901ee9629  CornfieldLabs_Ramanujan_Protocol.py
695724ee461b4f2e864e37dc49e5afc4fdb50684c0a8515124ab4761e2129870  README_COLLATZ_ADAPTIVE_EQUILIBRIUM.md
a542ebafc3721225dda3bd9f014f4c58acaf78ec8e0b939b1a1c96308a444228  README_COLLATZ_ARITHMETIC_BURST_EXTINCTION.md
8a14e76ef92b7c23bb04fed9f12949f5a31e117f88eef59b8e2206bc2b813db4  README_COLLATZ_ARITHMETIC_EXTINCTION.md
b99ef10d2fc3deaff1af139d46054a244baf5dc99595f3753e5ed157b9583a9a  README_COLLATZ_ARITHMETIC_RIGIDITY.md
5888f2ae7517ccedcf0dbe662458cfc174d99c29605ce3ee9450d9ba48defdd0  README_COLLATZ_ARITHMETIC_TRANSPORT.md
bc4813bc1ea641d074dc8407c941cf47a21d7a859353ef2379d39e39bf7fa924  README_COLLATZ_BINARY_EXTINCTION.md
3ef46c12cec7c4c412beeab1d49a7d739a5afc86a73150b0f325ccf98f84f017  README_COLLATZ_COLLECTIVE_CONVERGENCE.md
bf60ff5d2554cb109e2b803f8c93768c7e738e8bc856af3ac547860ec700387c  README_COLLATZ_COMPLEXITY_CONTRACTION.md
72ab7843b84b32ae3467463f7ac0106003fef935753abc69bf0f773b4f407f84  README_COLLATZ_CRITICAL_MASS_EXTINCTION.md
da5a75ba622afaa1e8c7a32c87de0c373cdaaebe960362128bd20bb266e33157  README_COLLATZ_DUAL_ARITHMETIC_CLOSURE.md
fc5bd032329e9d224aaad850bdcc9f0becb0aa370bf04715b710f9616571dfb5  README_COLLATZ_FINAL_HARVEST.md
5975370e9f415ed453a8a65e6886ab88fe84a8956d35155ab4400bc7fb0d5620  README_COLLATZ_INVERSE_BASIN_COMPLETION.md
134829a6034708d70ece6875ebb3d210a22d86b971d54270fd0fbd880bd623f7  README_COLLATZ_OMEGA.md
5fc438fcfce4bd157a81d69ce7ed405f644290b877123676275abe723f077ed1  README_COLLATZ_PERSISTENT_DESCENT.md
7d886b9e8d796d44a9e4980d2c9d95f2bd21f8b9b24d34af2690b4fa82b65917  README_COLLATZ_POPULATION_COLLAPSE.md
090711a0f16f21c96fd46e6f9d405c5a9f7a29a5b477811a0624a5de90de4d3b  README_COLLATZ_RECURSIVE_CLOSURE.md
72e58a3b5ba3251bea8ab0d8589aec912475d737bee62b12ef24b9d0edb8b766  README_COLLATZ_SINGULARITY_EXCLUSION.md
7906c1d3041b5c6e55f55bebe1bd16bb197574676a92ac69b546e07a5bc69876  README_COLLATZ_SPECTRAL_CARRY_CLOSURE.md
e1ea7aed356fd395dd99233060f987074216bd28a8e5f1a59e582e3eb669e990  README_COLLATZ_SPECTRAL_DISCREPANCY.md
83ee7c935d2eb62d01838d63ed268f30959b173ed9908554fe7a892ed5800f71  README_COLLATZ_SPECTRAL_EQUILIBRIUM.md
9a95a9aa60ca1af2333ea9191c017a98c16f67335b505cbca7b1b68c71443aa4  README_COLLATZ_SPECTRAL_MEMORY_COLLAPSE.md
d27a5eb1e6ce177bcdab1807fb70ca68a733eb82657d8137883db8e1187ac0ce  agent_gi_conjecture_generator.py
21e0fbdc06e7c5175587967c7a520d50c7d884551a1212020a4e4cb77486d0ca  critical_mass_replay.log
ae2e9e5016aeaad36c3fe0c2f2f15bae5ee322e8c0c187f4a58ad3c506df90b0  final_harvest_replay.log
```

## Research status

OPEN. The independent summable upper bound for the complete infinite survivor population remains unproved. The final module bounds a specified high-early-excursion subset only. Finite experiments, deterministic replay and hash integrity must not be interpreted as a universal proof.
"""

# ========================================================================
# LICENSE_NOTICE.txt
FILES['LICENSE_NOTICE.txt'] = r"""PolyForm Noncommercial License 1.0.0
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
Official license terms: https://polyformproject.org/licenses/noncommercial/1.0.0
Commercial uses not permitted by the license require separate authorization.
Contact: CornfieldLabsllc@gmail.com
Original source notices are preserved. This notice supplies the official license URL, not a modified version of the license terms.
"""

# ========================================================================
# README.md
FILES['README.md'] = r"""# CornfieldLabs Collatz Omega XXI — The Complete Arithmetic Engine

21 Collatz architectures, Agent GI (including GI 13), Ramanujan ledger utilities, all 85 files recovered from the two final research archives, and references/source fingerprints, in one Python distribution.

Requires Python 3.8+ (tested with Python 3.13). Standard library only for the Collatz workflows. No network connection required to run. No universal Collatz proof is claimed. The complete infinite survivor mass bound remains OPEN.

## Commands

```sh
python CornfieldLabs_Collatz_Omega_XXI.py list
python CornfieldLabs_Collatz_Omega_XXI.py check
python CornfieldLabs_Collatz_Omega_XXI.py readme 21
python CornfieldLabs_Collatz_Omega_XXI.py references
python CornfieldLabs_Collatz_Omega_XXI.py source 21
python CornfieldLabs_Collatz_Omega_XXI.py run 21 --max-shell 12 --out new_evidence.json
python CornfieldLabs_Collatz_Omega_XXI.py replay 21
python CornfieldLabs_Collatz_Omega_XXI.py replay all
python CornfieldLabs_Collatz_Omega_XXI.py extract Collatz_Research
```

The original code is stored as readable Python string literals, not reduced to substitutes or summaries. `run` and `replay` restore the exact source bytes into an isolated temporary directory and execute the selected original command in a subprocess. Relative output paths for `run` refer to the caller's working directory. `extract` restores every historical file plus these new companion documents; it refuses to overwrite an existing path. `check` validates embedded hashes and compiles all 23 source modules, without running experiments. SHA-256 checks detect mismatches against the embedded manifest, not external signatures or authenticated publication dates. `replay` uses the original evidence and documented pins; module 4 compares a fresh audit with the archived result excluding runtime fields. Module 20 replay restores its historical 20-module source scope, because its source manifest predates module 21. All original source bytes stay unchanged. Original resource limits and finite-test scopes remain. Heavy audits can take significant CPU and memory; no audit starts automatically. The full Ramanujan SAT experiment requires other project files not bundled here.

See REFERENCES_AND_SOURCES.md for literature, exact source fingerprints and development order. See LICENSE_NOTICE.txt for the copyright and official PolyForm Noncommercial 1.0.0 terms URL.
"""

# END HISTORICAL SOURCE AND DOCUMENTATION


def checked_bytes(name):
    data = FILES[name].encode('utf-8')
    if hashlib.sha256(data).hexdigest() != MANIFEST[name]:
        raise ValueError('Embedded file digest mismatch: ' + name)
    return data


def check():
    if set(FILES) != set(MANIFEST) or len(MODULES) != 21 or len(set(MODULES)) != 21:
        raise ValueError('Invalid archive inventory')
    for name in FILES:
        data = checked_bytes(name)
        if name.endswith('.py'):
            compile(data, name, 'exec')
    print(f'PASS: {len(FILES)} file hashes; {len(MODULES)+len(SUPPORT)} Python sources compile.')
    print('Universal Collatz proof status: OPEN')


def restore(path, historical20=False):
    # All names are fixed flat names; refuse unsafe paths and any overwrite.
    for name in FILES:
        if Path(name).name != name or name in ('.', '..'):
            raise ValueError('Unsafe archive name: ' + name)
        if historical20 and name == MODULES[20]:
            continue
        with (path/name).open('xb') as f:
            f.write(checked_bytes(name))


def module_index(value):
    if value.isdigit() and 1 <= int(value) <= len(MODULES):
        return int(value)
    for i, name in enumerate(MODULES, 1):
        if value.lower() in (name.lower(), name[:-3].lower(), name[len('CornfieldLabs_Collatz_'):-3].lower()):
            return i
    raise ValueError('Unknown module: '+value+' (use list)')


def show_list():
    print('CornfieldLabs Collatz Omega XXI | The Complete Arithmetic Engine')
    print('Universal proof: OPEN | 21 Collatz modules + 2 supporting engines')
    for i, name in enumerate(MODULES, 1):
        print(f'{i:02d}  {name[len("CornfieldLabs_Collatz_"):-3].replace("_", " ")}')
    print('Use --help for run, replay, extract, source, readme and references.')


def launch(i, args):
    with tempfile.TemporaryDirectory(prefix='collatz-omega-') as tmp:
        p=Path(tmp)
        restore(p)
        # Keep caller's CWD so requested output files persist after the run.
        return subprocess.call([sys.executable, str(p/MODULES[i-1]), *args])


def without_runtime(obj):
    if isinstance(obj, dict):
        return {k:without_runtime(v) for k,v in obj.items() if k != 'seconds'}
    if isinstance(obj, list):
        return [without_runtime(v) for v in obj]
    return obj


def replay(i):
    with tempfile.TemporaryDirectory(prefix='collatz-replay-') as tmp:
        p=Path(tmp)
        # Final Harvest's archived evidence hashes exactly 20 dedicated modules.
        restore(p, historical20=(i == 20))
        if i == 4:
            result=p/'fresh_recursive.json'
            code=subprocess.call([sys.executable, str(p/MODULES[i-1]), 'audit', '--out', str(result)], cwd=p, stdout=subprocess.DEVNULL)
            if code:
                return code
            old=json.loads(checked_bytes('COLLATZ_RECURSIVE_RESULTS.json'))
            new=json.loads(result.read_text(encoding='utf-8'))
            if without_runtime(old) != without_runtime(new):
                print('Recursive Closure replay mismatch', file=sys.stderr)
                return 1
            print('PASS: Recursive Closure historical result (timings excluded).')
            return 0
        return subprocess.call([sys.executable, str(p/MODULES[i-1]), *REPLAY_ARGS[i]], cwd=p)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='cmd')
    for name in ('list','check','references','status','license'):
        sub.add_parser(name)
    for name in ('source','readme','replay'):
        sub.add_parser(name).add_argument('module')
    r=sub.add_parser('run'); r.add_argument('module'); r.add_argument('arguments', nargs=argparse.REMAINDER)
    sub.add_parser('extract').add_argument('directory', type=Path)
    a=p.parse_args()
    if a.cmd in (None,'list'):
        show_list()
    elif a.cmd=='check':
        check()
    elif a.cmd=='status':
        print('OPEN: independent summable upper bound on the complete infinite survivor population remains unproved.')
    elif a.cmd in ('references','license'):
        print(checked_bytes('REFERENCES_AND_SOURCES.md' if a.cmd=='references' else 'LICENSE_NOTICE.txt').decode(), end='')
    elif a.cmd=='extract':
        a.directory.mkdir(parents=True, exist_ok=False)
        restore(a.directory)
        print(f'Extracted {len(FILES)} files to {a.directory.resolve()}')
    elif a.cmd=='replay':
        ids=range(1,22) if a.module.lower()=='all' else [module_index(a.module)]
        failed=[]
        for i in ids:
            print(f'REPLAY {i:02d}: {MODULES[i-1]}', flush=True)
            code=replay(i)
            if code: failed.append(i)
            print('PASS' if code==0 else f'FAILED (exit {code})', flush=True)
        if failed:
            print('Replay failures:',failed, file=sys.stderr)
            return 1
        print('Requested finite replays passed; universal proof remains OPEN.')
    else:
        i=module_index(a.module)
        name=MODULES[i-1]
        if a.cmd=='run':
            args=a.arguments
            if args[:1]==['--']: args=args[1:]
            return launch(i,args or ['--help'])
        if a.cmd=='readme':
            name='README_COLLATZ_'+name[len('CornfieldLabs_Collatz_'):-3].upper()+'.md'
        print(checked_bytes(name).decode(),end='')
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as exc:
        print('ERROR:', exc, file=sys.stderr)
        raise SystemExit(1)
