#!/usr/bin/env python3
"""
NVIDIA GPU DIAGNOSTIC SUITE - v1.0
Author: Albert Sandro Mamu
Status: ENHANCED WITH BITCOIN MINING & COMPREHENSIVE CRYPTO SIMULATIONS
"""

import GPUtil
import pynvml
import psutil
import time
import sys
import os
import requests
import json
from datetime import datetime, timedelta

class NVIDIA_Diagnostic_Core:
    def __init__(self):
        """Initialize NVIDIA ML with enhanced crypto mining simulations"""
        try:
            pynvml.nvmlInit()
            self.gpu_count = pynvml.nvmlDeviceGetCount()
            self.diagnostics = {}
            self.usage_data = {}
            self.gpu_pricing_db = self._initialize_pricing_database()
            print(f"Detected {self.gpu_count} NVIDIA GPU(s)")
            self._initialize_usage_tracking()
        except Exception as e:
            print(f"[CRITICAL] NVIDIA ML initialization failed - {e}")
            sys.exit(1)
    
    def _initialize_pricing_database(self):
        """Initialize GPU pricing database with current market rates and mining performance"""
        return {
            'RTX 4090': {
                'new_usd': 1599, 'used_usd': 1200, 
                'hashrate_eth': 0, 'hashrate_btc': 120, 'hashrate_sol': 0, 'hashrate_rvn': 65,
                'power_usage': 450, 'ai_perf': 'Ultra', 'mining_efficiency': 'High'
            },
            'RTX 4080': {
                'new_usd': 1199, 'used_usd': 850,
                'hashrate_eth': 0, 'hashrate_btc': 90, 'hashrate_sol': 0, 'hashrate_rvn': 50,
                'power_usage': 320, 'ai_perf': 'High', 'mining_efficiency': 'High'
            },
            'RTX 4070': {
                'new_usd': 599, 'used_usd': 450,
                'hashrate_eth': 0, 'hashrate_btc': 70, 'hashrate_sol': 0, 'hashrate_rvn': 40,
                'power_usage': 200, 'ai_perf': 'High', 'mining_efficiency': 'Medium'
            },
            'RTX 4060': {
                'new_usd': 299, 'used_usd': 250,
                'hashrate_eth': 0, 'hashrate_btc': 40, 'hashrate_sol': 0, 'hashrate_rvn': 25,
                'power_usage': 115, 'ai_perf': 'Medium', 'mining_efficiency': 'Low'
            },
            'RTX 3090': {
                'new_usd': 1499, 'used_usd': 900,
                'hashrate_eth': 120, 'hashrate_btc': 110, 'hashrate_sol': 0, 'hashrate_rvn': 60,
                'power_usage': 350, 'ai_perf': 'Ultra', 'mining_efficiency': 'High'
            },
            'RTX 3080': {
                'new_usd': 699, 'used_usd': 400,
                'hashrate_eth': 100, 'hashrate_btc': 85, 'hashrate_sol': 0, 'hashrate_rvn': 45,
                'power_usage': 320, 'ai_perf': 'High', 'mining_efficiency': 'High'
            },
            'RTX 3070': {
                'new_usd': 499, 'used_usd': 300,
                'hashrate_eth': 60, 'hashrate_btc': 60, 'hashrate_sol': 0, 'hashrate_rvn': 30,
                'power_usage': 220, 'ai_perf': 'High', 'mining_efficiency': 'Medium'
            },
            'RTX 3060': {
                'new_usd': 329, 'used_usd': 200,
                'hashrate_eth': 50, 'hashrate_btc': 45, 'hashrate_sol': 0, 'hashrate_rvn': 22,
                'power_usage': 170, 'ai_perf': 'Medium', 'mining_efficiency': 'Medium'
            },
            'RTX 3050': {
                'new_usd': 249, 'used_usd': 150,
                'hashrate_eth': 0, 'hashrate_btc': 25, 'hashrate_sol': 0, 'hashrate_rvn': 12,
                'power_usage': 130, 'ai_perf': 'Basic', 'mining_efficiency': 'Low'
            },
            'GTX 1660': {
                'new_usd': 199, 'used_usd': 100,
                'hashrate_eth': 30, 'hashrate_btc': 20, 'hashrate_sol': 0, 'hashrate_rvn': 10,
                'power_usage': 125, 'ai_perf': 'Basic', 'mining_efficiency': 'Low'
            },
        }
    
    def _initialize_usage_tracking(self):
        """Initialize GPU usage duration tracking system"""
        for i in range(self.gpu_count):
            self.usage_data[i] = {
                'first_detected': None,
                'total_power_on_time': 0,
                'last_checkpoint': time.time(),
                'usage_sessions': []
            }
    
    def simulate_bitcoin_mining(self, gpu_name, power_usage):
        """Simulate Bitcoin mining performance using SHA-256 algorithm"""
        gpu_name_clean = self._clean_gpu_name(gpu_name)
        
        for model, data in self.gpu_pricing_db.items():
            if model in gpu_name_clean:
                hashrate_btc = data.get('hashrate_btc', 0)  # MH/s for SHA-256
                
                # Bitcoin mining parameters (hypothetical for educational purposes)
                bitcoin_difficulty = 80000000000000  # Current network difficulty
                block_reward = 6.25  # BTC per block
                blocks_per_day = 144  # 6 blocks per hour * 24
                
                # Calculate daily Bitcoin production
                if hashrate_btc > 0:
                    daily_btc = (hashrate_btc * 1000000 * 86400 * block_reward) / (bitcoin_difficulty * 2**32)
                    daily_btc_revenue = daily_btc * 45000  # Assuming $45,000 BTC price
                else:
                    daily_btc = 0
                    daily_btc_revenue = 0
                
                # Alternative cryptocurrencies using similar algorithms
                hashrate_rvn = data.get('hashrate_rvn', 0)  # Ravencoin (KAWPOW)
                rvn_daily_revenue = hashrate_rvn * 0.15  # Simplified calculation
                
                # Power cost calculation
                power_cost_per_day = (power_usage * 24 / 1000) * 0.12  # $0.12 per kWh
                
                # Net profit calculations
                net_btc_profit = daily_btc_revenue - power_cost_per_day
                net_rvn_profit = rvn_daily_revenue - power_cost_per_day
                
                # Mining viability assessment
                total_profit = max(net_btc_profit, net_rvn_profit, 0)
                if total_profit > 2:
                    viability = "HIGHLY PROFITABLE"
                elif total_profit > 0.5:
                    viability = "MODERATELY PROFITABLE"
                elif total_profit > 0:
                    viability = "SLIGHTLY PROFITABLE"
                else:
                    viability = "NOT PROFITABLE"
                
                # ROI calculation
                gpu_price = data.get('used_usd', data.get('new_usd', 1000))
                if total_profit > 0:
                    roi_days = gpu_price / total_profit
                else:
                    roi_days = float('inf')
                
                return {
                    'bitcoin': {
                        'hashrate': hashrate_btc,
                        'daily_btc': daily_btc,
                        'daily_revenue': daily_btc_revenue,
                        'net_profit': net_btc_profit
                    },
                    'ravencoin': {
                        'hashrate': hashrate_rvn,
                        'daily_revenue': rvn_daily_revenue,
                        'net_profit': net_rvn_profit
                    },
                    'power_cost_per_day': power_cost_per_day,
                    'total_net_profit': total_profit,
                    'mining_viability': viability,
                    'roi_days': roi_days,
                    'recommended_coin': 'BITCOIN' if net_btc_profit > net_rvn_profit else 'RAVENCOIN'
                }
        
        return {
            'bitcoin': {'hashrate': 0, 'daily_btc': 0, 'daily_revenue': 0, 'net_profit': 0},
            'ravencoin': {'hashrate': 0, 'daily_revenue': 0, 'net_profit': 0},
            'power_cost_per_day': 0,
            'total_net_profit': 0,
            'mining_viability': "NOT SUPPORTED",
            'roi_days': float('inf'),
            'recommended_coin': 'NONE'
        }
    
    def simulate_altcoin_mining(self, gpu_name, power_usage):
        """Simulate alternative cryptocurrency mining (Ethereum, Solana, etc.)"""
        gpu_name_clean = self._clean_gpu_name(gpu_name)
        
        for model, data in self.gpu_pricing_db.items():
            if model in gpu_name_clean:
                hashrate_eth = data.get('hashrate_eth', 0)
                hashrate_sol = data.get('hashrate_sol', 0)
                
                # Current mining profitability assumptions
                eth_revenue_per_mh = 0.05  # USD per day per MH/s
                sol_revenue_per_mh = 0.08  # USD per day per MH/s
                
                # Calculate daily revenue
                daily_eth_revenue = hashrate_eth * eth_revenue_per_mh
                daily_sol_revenue = hashrate_sol * sol_revenue_per_mh
                
                # Power cost
                power_cost_per_day = (power_usage * 24 / 1000) * 0.12
                
                # Net profit
                net_eth_profit = daily_eth_revenue - power_cost_per_day
                net_sol_profit = daily_sol_revenue - power_cost_per_day
                
                # Best coin selection
                best_profit = max(net_eth_profit, net_sol_profit)
                best_coin = 'ETHEREUM' if net_eth_profit > net_sol_profit else 'SOLANA' if net_sol_profit > 0 else 'NONE'
                
                return {
                    'ethereum': {
                        'hashrate': hashrate_eth,
                        'daily_revenue': daily_eth_revenue,
                        'net_profit': net_eth_profit
                    },
                    'solana': {
                        'hashrate': hashrate_sol,
                        'daily_revenue': daily_sol_revenue,
                        'net_profit': net_sol_profit
                    },
                    'power_cost_per_day': power_cost_per_day,
                    'best_coin': best_coin,
                    'best_profit': best_profit
                }
        
        return {
            'ethereum': {'hashrate': 0, 'daily_revenue': 0, 'net_profit': 0},
            'solana': {'hashrate': 0, 'daily_revenue': 0, 'net_profit': 0},
            'power_cost_per_day': 0,
            'best_coin': 'NONE',
            'best_profit': 0
        }
    
    def estimate_gpu_price(self, gpu_name, usage_duration):
        """Estimate current market price based on GPU model and usage"""
        gpu_name_clean = self._clean_gpu_name(gpu_name)
        
        for model, data in self.gpu_pricing_db.items():
            if model in gpu_name_clean:
                base_price_new = data['new_usd']
                base_price_used = data['used_usd']
                
                # Price depreciation based on usage duration
                if usage_duration:
                    usage_hours = usage_duration.total_seconds() / 3600
                    
                    # Depreciation curve
                    if usage_hours > 20000:
                        depreciation = 0.6
                    elif usage_hours > 10000:
                        depreciation = 0.4
                    elif usage_hours > 5000:
                        depreciation = 0.2
                    else:
                        depreciation = 0.1
                    
                    estimated_price = base_price_new * (1 - depreciation)
                else:
                    estimated_price = base_price_used
                
                return {
                    'model': model,
                    'estimated_price_usd': round(estimated_price),
                    'new_price_usd': base_price_new,
                    'depreciation_rate': f"{(depreciation * 100):.1f}%" if 'depreciation' in locals() else "Unknown",
                    'price_category': self._get_price_category(estimated_price)
                }
        
        return {
            'model': gpu_name_clean,
            'estimated_price_usd': 'Unknown',
            'new_price_usd': 'Unknown',
            'depreciation_rate': 'Unknown',
            'price_category': 'Unknown'
        }
    
    def _clean_gpu_name(self, gpu_name):
        """Clean GPU name for matching with database"""
        if isinstance(gpu_name, bytes):
            gpu_name = gpu_name.decode('utf-8', errors='ignore')
        return gpu_name.upper().replace('NVIDIA', '').replace('GEFORCE', '').strip()
    
    def _get_price_category(self, price):
        """Categorize GPU price range"""
        if price >= 1000:
            return "Flagship"
        elif price >= 500:
            return "High-End"
        elif price >= 300:
            return "Mid-Range"
        elif price >= 150:
            return "Budget"
        else:
            return "Entry-Level"
    
    def simulate_ai_performance(self, gpu_name, vram_gb, cuda_cores):
        """Simulate AI/ML performance capabilities"""
        gpu_name_clean = self._clean_gpu_name(gpu_name)
        
        # AI Performance Scoring
        ai_score = 0
        
        # VRAM scoring (critical for AI)
        if vram_gb >= 24:
            ai_score += 100
            vram_rating = "Excellent"
            ai_models = "Large LLMs, Diffusion Models, Complex CNNs"
        elif vram_gb >= 16:
            ai_score += 80
            vram_rating = "Very Good"
            ai_models = "Medium LLMs, Stable Diffusion, Most CNNs"
        elif vram_gb >= 12:
            ai_score += 60
            vram_rating = "Good"
            ai_models = "Small LLMs, Basic Diffusion, Large CNNs"
        elif vram_gb >= 8:
            ai_score += 40
            vram_rating = "Moderate"
            ai_models = "Basic CNNs, RNNs, Transformer Layers"
        else:
            ai_score += 20
            vram_rating = "Limited"
            ai_models = "Small CNNs, Basic ML Models"
        
        # CUDA Cores scoring
        if cuda_cores >= 10000:
            ai_score += 50
            compute_rating = "Extreme"
        elif cuda_cores >= 5000:
            ai_score += 40
            compute_rating = "High"
        elif cuda_cores >= 3000:
            ai_score += 30
            compute_rating = "Good"
        elif cuda_cores >= 1500:
            ai_score += 20
            compute_rating = "Moderate"
        else:
            ai_score += 10
            compute_rating = "Basic"
        
        # Overall AI Capability Rating
        if ai_score >= 130:
            ai_rating = "AI WORKSTATION"
            recommendation = "Ideal for professional AI development"
        elif ai_score >= 100:
            ai_rating = "AI ENTHUSIAST"
            recommendation = "Excellent for most AI tasks"
        elif ai_score >= 70:
            ai_rating = "AI CAPABLE"
            recommendation = "Good for learning and medium AI tasks"
        elif ai_score >= 50:
            ai_rating = "AI BASIC"
            recommendation = "Suitable for basic ML projects"
        else:
            ai_rating = "AI LIMITED"
            recommendation = "Not recommended for serious AI work"
        
        return {
            'ai_score': ai_score,
            'ai_rating': ai_rating,
            'vram_rating': vram_rating,
            'compute_rating': compute_rating,
            'supported_models': ai_models,
            'recommendation': recommendation
        }
    
    def analyze_pricing(self):
        """Comprehensive GPU pricing analysis"""
        print("\n" + "="*60)
        print("GPU PRICING ANALYSIS - CURRENT MARKET ESTIMATES")
        print("="*60)
        
        for i in range(self.gpu_count):
            try:
                handle = pynvml.nvmlDeviceGetHandleByIndex(i)
                name = pynvml.nvmlDeviceGetName(handle)
                usage_duration = self.calculate_usage_duration(i)
                
                print(f"\n[PRICING] GPU {i}: {name.decode() if isinstance(name, bytes) else name}")
                
                price_info = self.estimate_gpu_price(name, usage_duration)
                
                print(f"   Detected Model: {price_info['model']}")
                print(f"   Estimated Current Value: ${price_info['estimated_price_usd']}")
                print(f"   Original New Price: ${price_info['new_price_usd']}")
                print(f"   Depreciation Rate: {price_info['depreciation_rate']}")
                print(f"   Price Category: {price_info['price_category']}")
                
                if i in self.diagnostics:
                    self.diagnostics[i]['pricing_info'] = price_info
                
            except Exception as e:
                print(f"[ERROR] Pricing analysis for GPU {i}: {e}")
    
    def simulate_comprehensive_mining(self):
        """Comprehensive mining simulation for all major cryptocurrencies"""
        print("\n" + "="*60)
        print("COMPREHENSIVE MINING SIMULATION - ALL MAJOR COINS")
        print("="*60)
        
        for i in range(self.gpu_count):
            try:
                handle = pynvml.nvmlDeviceGetHandleByIndex(i)
                name = pynvml.nvmlDeviceGetName(handle)
                power_usage = pynvml.nvmlDeviceGetPowerUsage(handle) / 1000.0
                
                print(f"\n[MINING SIMULATION] GPU {i}: {name.decode() if isinstance(name, bytes) else name}")
                
                # Bitcoin & SHA-256 coins simulation
                btc_mining = self.simulate_bitcoin_mining(name, power_usage)
                altcoin_mining = self.simulate_altcoin_mining(name, power_usage)
                
                print(f"\n   [BITCOIN & SHA-256 COINS]")
                print(f"      Bitcoin Hashrate: {btc_mining['bitcoin']['hashrate']} MH/s")
                print(f"      Daily BTC: {btc_mining['bitcoin']['daily_btc']:.8f} BTC")
                print(f"      Daily Revenue: ${btc_mining['bitcoin']['daily_revenue']:.2f}")
                print(f"      Net Profit: ${btc_mining['bitcoin']['net_profit']:.2f}")
                
                print(f"\n   [RAVENCOIN - KAWPOW]")
                print(f"      Ravencoin Hashrate: {btc_mining['ravencoin']['hashrate']} MH/s")
                print(f"      Daily Revenue: ${btc_mining['ravencoin']['daily_revenue']:.2f}")
                print(f"      Net Profit: ${btc_mining['ravencoin']['net_profit']:.2f}")
                
                print(f"\n   [ETHEREUM & SOLANA]")
                print(f"      Ethereum Hashrate: {altcoin_mining['ethereum']['hashrate']} MH/s")
                print(f"      Ethereum Profit: ${altcoin_mining['ethereum']['net_profit']:.2f}")
                print(f"      Solana Profit: ${altcoin_mining['solana']['net_profit']:.2f}")
                
                print(f"\n   [MINING SUMMARY]")
                print(f"      Power Cost/Day: ${btc_mining['power_cost_per_day']:.2f}")
                print(f"      Total Net Profit: ${btc_mining['total_net_profit']:.2f}")
                print(f"      Mining Viability: {btc_mining['mining_viability']}")
                print(f"      ROI Period: {btc_mining['roi_days']:.0f} days")
                print(f"      Recommended Coin: {btc_mining['recommended_coin']}")
                print(f"      Best Altcoin: {altcoin_mining['best_coin']}")
                
                # Store mining data
                if i in self.diagnostics:
                    self.diagnostics[i]['bitcoin_mining'] = btc_mining
                    self.diagnostics[i]['altcoin_mining'] = altcoin_mining
                    self.diagnostics[i]['mining_viability'] = btc_mining['mining_viability']
                    self.diagnostics[i]['roi_days'] = btc_mining['roi_days']
                
            except Exception as e:
                print(f"[ERROR] Mining simulation for GPU {i}: {e}")
    
    def simulate_ai_performance_suite(self):
        """Comprehensive AI performance simulation"""
        print("\n" + "="*60)
        print("AI/ML PERFORMANCE SIMULATION")
        print("="*60)
        
        for i in range(self.gpu_count):
            try:
                handle = pynvml.nvmlDeviceGetHandleByIndex(i)
                name = pynvml.nvmlDeviceGetName(handle)
                mem_info = pynvml.nvmlDeviceGetMemoryInfo(handle)
                vram_gb = mem_info.total // (1024**3)
                
                try:
                    cuda_cores = pynvml.nvmlDeviceGetNumGpuCores(handle)
                except:
                    cuda_cores = 0
                
                print(f"\n[AI SIMULATION] GPU {i}: {name.decode() if isinstance(name, bytes) else name}")
                
                ai_data = self.simulate_ai_performance(name, vram_gb, cuda_cores)
                
                print(f"   AI Capability Score: {ai_data['ai_score']}/150")
                print(f"   AI Rating: {ai_data['ai_rating']}")
                print(f"   VRAM Rating: {ai_data['vram_rating']} ({vram_gb}GB)")
                print(f"   Compute Rating: {ai_data['compute_rating']}")
                print(f"   Supported Models: {ai_data['supported_models']}")
                print(f"   Recommendation: {ai_data['recommendation']}")
                
                if i in self.diagnostics:
                    self.diagnostics[i]['ai_simulation'] = ai_data
                
            except Exception as e:
                print(f"[ERROR] AI simulation for GPU {i}: {e}")
    
    def calculate_usage_duration(self, gpu_index):
        """Calculate total usage duration for specific GPU"""
        try:
            handle = pynvml.nvmlDeviceGetHandleByIndex(gpu_index)
            
            try:
                power_on_time = pynvml.nvmlDeviceGetBoardPowerOnTime(handle)
                if power_on_time > 0:
                    return timedelta(milliseconds=power_on_time)
            except:
                pass
            
            current_time = time.time()
            if self.usage_data[gpu_index]['first_detected'] is None:
                self.usage_data[gpu_index]['first_detected'] = current_time
            
            session_duration = current_time - self.usage_data[gpu_index]['last_checkpoint']
            self.usage_data[gpu_index]['total_power_on_time'] += session_duration
            self.usage_data[gpu_index]['last_checkpoint'] = current_time
            
            return timedelta(seconds=self.usage_data[gpu_index]['total_power_on_time'])
            
        except Exception as e:
            print(f"[WARNING] Usage tracking error for GPU {gpu_index}: {e}")
            return timedelta(0)
    
    def analyze_usage_duration(self):
        """Comprehensive analysis of GPU usage duration"""
        print("\n" + "="*60)
        print("GPU USAGE DURATION ANALYSIS - LIFETIME TRACKING")
        print("="*60)
        
        for i in range(self.gpu_count):
            try:
                handle = pynvml.nvmlDeviceGetHandleByIndex(i)
                name = pynvml.nvmlDeviceGetName(handle)
                
                print(f"\n[USAGE] GPU {i}: {name.decode() if isinstance(name, bytes) else name}")
                
                usage_duration = self.calculate_usage_duration(i)
                print(f"   Total Power On Time: {self.format_duration(usage_duration)}")
                
                if usage_duration:
                    total_hours = usage_duration.total_seconds() / 3600
                    
                    if total_hours > 20000:
                        lifetime_status = "AGED - HIGH USAGE"
                    elif total_hours > 10000:
                        lifetime_status = "MATURE - MODERATE USAGE"
                    elif total_hours > 5000:
                        lifetime_status = "BROKEN-IN - LIGHT USAGE"
                    else:
                        lifetime_status = "NEW - LOW USAGE"
                    
                    print(f"   Lifetime Status: {lifetime_status}")
                
                if i in self.diagnostics:
                    self.diagnostics[i]['usage_duration'] = usage_duration
                    self.diagnostics[i]['lifetime_status'] = lifetime_status
                
            except Exception as e:
                print(f"[ERROR] Usage analysis for GPU {i}: {e}")
    
    def analyze_quality(self):
        """Deep analysis of GPU quality and specifications"""
        print("\n" + "="*60)
        print("GPU QUALITY ANALYSIS")
        print("="*60)
        
        for i in range(self.gpu_count):
            try:
                handle = pynvml.nvmlDeviceGetHandleByIndex(i)
                name = pynvml.nvmlDeviceGetName(handle)
                mem_info = pynvml.nvmlDeviceGetMemoryInfo(handle)
                
                quality_score = 0
                print(f"\n[QUALITY] GPU {i}: {name.decode() if isinstance(name, bytes) else name}")
                print(f"   VRAM: {mem_info.total // (1024**3)} GB")
                
                try:
                    mem_type = pynvml.nvmlDeviceGetMemoryType(handle)
                    mem_quality = "GDDR6X/6" if "GDDR6" in str(mem_type) else "GDDR5/Other"
                    print(f"   Memory Type: {mem_quality}")
                    quality_score += 20 if "GDDR6" in str(mem_type) else 10
                except:
                    print(f"   Memory Type: Unknown")
                
                try:
                    cuda_cores = pynvml.nvmlDeviceGetNumGpuCores(handle)
                    max_clock = pynvml.nvmlDeviceGetMaxClockInfo(handle, pynvml.NVML_CLOCK_GRAPHICS)
                    print(f"   CUDA Cores: {cuda_cores}")
                    print(f"   Max Clock: {max_clock} MHz")
                    quality_score += 15 if cuda_cores > 2000 else 10
                except:
                    pass
                
                quality_rating = "EXCELLENT" if quality_score >= 30 else "GOOD" if quality_score >= 20 else "BASIC"
                print(f"   QUALITY RATING: {quality_rating} ({quality_score}/35)")
                
                if i not in self.diagnostics:
                    self.diagnostics[i] = {}
                self.diagnostics[i]['quality_score'] = quality_score
                self.diagnostics[i]['quality_rating'] = quality_rating
                
            except Exception as e:
                print(f"[ERROR] Quality analysis for GPU {i}: {e}")
    
    def monitor_performance(self, duration=5):
        """Real-time performance monitoring"""
        print(f"\n" + "="*60)
        print(f"PERFORMANCE MONITORING - {duration}s REAL-TIME ANALYSIS")
        print("="*60)
        
        for i in range(self.gpu_count):
            try:
                handle = pynvml.nvmlDeviceGetHandleByIndex(i)
                name = pynvml.nvmlDeviceGetName(handle)
                
                print(f"\n[PERFORMANCE] GPU {i}: {name.decode() if isinstance(name, bytes) else name}")
                print("Time(s) | Util% | Memory% | TempC | PowerW | ClockMHz")
                print("-" * 55)
                
                start_time = time.time()
                sample_count = 0
                max_utilization = 0
                max_temperature = 0
                max_power = 0
                
                while time.time() - start_time < duration:
                    util = pynvml.nvmlDeviceGetUtilizationRates(handle)
                    temp = pynvml.nvmlDeviceGetTemperature(handle, pynvml.NVML_TEMPERATURE_GPU)
                    power = pynvml.nvmlDeviceGetPowerUsage(handle) / 1000.0
                    clock = pynvml.nvmlDeviceGetClockInfo(handle, pynvml.NVML_CLOCK_GRAPHICS)
                    mem_info = pynvml.nvmlDeviceGetMemoryInfo(handle)
                    mem_util = (mem_info.used / mem_info.total) * 100
                    
                    max_utilization = max(max_utilization, util.gpu)
                    max_temperature = max(max_temperature, temp)
                    max_power = max(max_power, power)
                    
                    print(f"{sample_count:6.1f} | {util.gpu:5.1f} | {mem_util:7.1f} | {temp:5.1f} | {power:6.1f} | {clock:8.1f}")
                    
                    sample_count += 1
                    time.sleep(1)
                
                print(f"\n[SUMMARY] Performance Results:")
                print(f"   Peak GPU Utilization: {max_utilization:.1f}%")
                print(f"   Maximum Temperature: {max_temperature}C")
                print(f"   Peak Power Draw: {max_power:.1f}W")
                
                perf_rating = "EXCELLENT" if max_utilization > 90 else "GOOD" if max_utilization > 70 else "MODERATE"
                print(f"   PERFORMANCE RATING: {perf_rating}")
                
                if i in self.diagnostics:
                    self.diagnostics[i]['performance_rating'] = perf_rating
                    self.diagnostics[i]['max_utilization'] = max_utilization
                    self.diagnostics[i]['max_temperature'] = max_temperature
                    self.diagnostics[i]['max_power'] = max_power
                
            except Exception as e:
                print(f"[ERROR] Performance monitoring for GPU {i}: {e}")
    
    def check_health(self):
        """Comprehensive health diagnostics"""
        print("\n" + "="*60)
        print("GPU HEALTH DIAGNOSTICS")
        print("="*60)
        
        for i in range(self.gpu_count):
            try:
                handle = pynvml.nvmlDeviceGetHandleByIndex(i)
                name = pynvml.nvmlDeviceGetName(handle)
                
                print(f"\n[HEALTH] GPU {i}: {name.decode() if isinstance(name, bytes) else name}")
                
                health_issues = []
                warnings = []
                
                try:
                    temp = pynvml.nvmlDeviceGetTemperature(handle, pynvml.NVML_TEMPERATURE_GPU)
                    print(f"   Current Temperature: {temp}C")
                    
                    if temp > 85:
                        health_issues.append(f"CRITICAL: High temperature ({temp}C)")
                    elif temp > 75:
                        warnings.append(f"WARNING: Elevated temperature ({temp}C)")
                except:
                    pass
                
                try:
                    fan_speed = pynvml.nvmlDeviceGetFanSpeed(handle)
                    print(f"   Fan Speed: {fan_speed}%")
                    
                    if fan_speed == 0 and temp > 60:
                        health_issues.append("CRITICAL: Fan failure detected")
                    elif fan_speed > 90:
                        warnings.append("WARNING: Fan running at maximum speed")
                except:
                    print(f"   Fan Speed: Unavailable")
                
                if health_issues:
                    health_status = "CRITICAL"
                    print(f"   HEALTH STATUS: {health_status}")
                    for issue in health_issues:
                        print(f"      * {issue}")
                elif warnings:
                    health_status = "WARNING"
                    print(f"   HEALTH STATUS: {health_status}")
                    for warning in warnings:
                        print(f"      * {warning}")
                else:
                    health_status = "HEALTHY"
                    print(f"   HEALTH STATUS: {health_status}")
                
                if i in self.diagnostics:
                    self.diagnostics[i]['health_status'] = health_status
                    self.diagnostics[i]['health_issues'] = health_issues
                    self.diagnostics[i]['warnings'] = warnings
                
            except Exception as e:
                print(f"[ERROR] Health check for GPU {i}: {e}")
    
    def format_duration(self, duration):
        """Format timedelta into human-readable format"""
        if not duration:
            return "Unknown"
        
        total_seconds = int(duration.total_seconds())
        days = total_seconds // 86400
        hours = (total_seconds % 86400) // 3600
        minutes = (total_seconds % 3600) // 60
        
        if days > 0:
            return f"{days}d {hours}h {minutes}m"
        elif hours > 0:
            return f"{hours}h {minutes}m"
        else:
            return f"{minutes}m"
    
    def generate_report(self):
        """Generate comprehensive diagnostic report"""
        print("\n" + "="*80)
        print("DIAGNOSTIC REPORT - COMPREHENSIVE GPU ANALYSIS")
        print("="*80)
        print(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        for i in self.diagnostics:
            print(f"\n" + "-" * 50)
            print(f"GPU {i} COMPREHENSIVE ASSESSMENT:")
            print(f"  Quality: {self.diagnostics[i].get('quality_rating', 'N/A')}")
            print(f"  Performance: {self.diagnostics[i].get('performance_rating', 'N/A')}")
            print(f"  Health: {self.diagnostics[i].get('health_status', 'N/A')}")
            print(f"  Usage Duration: {self.format_duration(self.diagnostics[i].get('usage_duration'))}")
            print(f"  Lifetime Status: {self.diagnostics[i].get('lifetime_status', 'N/A')}")
            
            pricing = self.diagnostics[i].get('pricing_info', {})
            if pricing:
                print(f"  Estimated Value: ${pricing.get('estimated_price_usd', 'N/A')}")
            
            mining = self.diagnostics[i].get('bitcoin_mining', {})
            if mining:
                print(f"  Mining Viability: {mining.get('mining_viability', 'N/A')}")
                print(f"  Daily Profit: ${mining.get('total_net_profit', 0):.2f}")
                print(f"  ROI Period: {mining.get('roi_days', 'N/A')} days")
            
            ai = self.diagnostics[i].get('ai_simulation', {})
            if ai:
                print(f"  AI Rating: {ai.get('ai_rating', 'N/A')}")
            
            # Final recommendation
            health = self.diagnostics[i].get('health_status', 'UNKNOWN')
            mining_viable = mining.get('mining_viability', '') in ['HIGHLY PROFITABLE', 'MODERATELY PROFITABLE']
            roi_days = mining.get('roi_days', float('inf'))
            
            if health == "CRITICAL":
                recommendation = "IMMEDIATE MAINTENANCE REQUIRED"
            elif mining_viable and roi_days < 365:
                recommendation = "HIGHLY PROFITABLE FOR MINING - RECOMMENDED"
            elif mining_viable:
                recommendation = "PROFITABLE FOR MINING - CONSIDER"
            elif ai.get('ai_rating', '') in ['AI WORKSTATION', 'AI ENTHUSIAST']:
                recommendation = "EXCELLENT FOR AI/ML WORKLOADS"
            else:
                recommendation = "SUITABLE FOR GENERAL COMPUTING"
            
            print(f"  RECOMMENDATION: {recommendation}")
    
    def cleanup(self):
        """Cleanup NVIDIA ML resources"""
        try:
            pynvml.nvmlShutdown()
        except:
            pass

def main():
    """Main execution function"""
    diagnostic = NVIDIA_Diagnostic_Core()
    
    try:
        diagnostic.analyze_quality()
        diagnostic.analyze_usage_duration()
        diagnostic.analyze_pricing()
        diagnostic.simulate_comprehensive_mining()  # UPDATED: Now includes Bitcoin
        diagnostic.simulate_ai_performance_suite()
        diagnostic.monitor_performance(duration=5)
        diagnostic.check_health()
        diagnostic.generate_report()
        
    except KeyboardInterrupt:
        print("\n[INFO] Diagnostics interrupted by user")
    except Exception as e:
        print(f"\n[CRITICAL] Error: {e}")
    finally:
        diagnostic.cleanup()
        print(f"\n[COMPLETE] diagnostics finished.")

if __name__ == "__main__":
    try:
        gpus = GPUtil.getGPUs()
        if not gpus:
            print("[ERROR] No NVIDIA GPUs detected. Exiting.")
            sys.exit(1)
        main()
    except Exception as e:
        print(f"[ERROR] System check failed: {e}")
        print("[INFO] Ensure NVIDIA drivers are installed and GPU is accessible")