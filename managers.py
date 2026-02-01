# 管理器（音效）
import pygame
import numpy as np

class SoundManager:
    def __init__(self):
        self.sounds = {}
        self.bgm_playing = False
        self._generate_sounds()
        
    def _generate_beep(self, freq, duration, volume=0.3, fade=True):
        """生成柔和音效"""
        sample_rate = 44100
        samples = int(sample_rate * duration)
        t = np.linspace(0, duration, samples, False)
        
        wave = np.sin(freq * t * 2 * np.pi) * volume
        
        if fade and duration > 0.05:
            fade_len = min(int(sample_rate * 0.05), samples // 4)
            fade_out = np.linspace(1, 0, fade_len)
            wave[-fade_len:] *= fade_out
            fade_in = np.linspace(0, 1, fade_len)
            wave[:fade_len] *= fade_in
        
        wave = np.clip(wave, -0.8, 0.8)
        audio = (wave * 32767).astype(np.int16)
        stereo = np.column_stack((audio, audio))
        return pygame.sndarray.make_sound(stereo)
    
    def _generate_sounds(self):
        try:
            self.sounds['move'] = self._generate_beep(220, 0.05, 0.15)
            self.sounds['rotate'] = self._generate_beep(330, 0.08, 0.2)
            self.sounds['drop'] = self._generate_beep(150, 0.1, 0.25)
            self.sounds['clear'] = self._generate_beep(440, 0.15, 0.25)
            self.sounds['tetris'] = self._generate_beep(523, 0.3, 0.3)
            self.sounds['gameover'] = self._generate_beep(100, 0.5, 0.3)
            self._create_soft_bgm()
        except:
            pass
    
    def _create_soft_bgm(self):
        """创建柔和的背景音乐"""
        try:
            sample_rate = 44100
            bpm = 80
            beat_duration = 60 / bpm
            
            chords = [
                [261.63, 329.63, 392.00],
                [196.00, 246.94, 293.66],
                [220.00, 261.63, 329.63],
                [174.61, 220.00, 261.63],
            ]
            
            all_samples = []
            volume = 0.08
            
            for chord in chords:
                duration = beat_duration * 2
                samples = int(sample_rate * duration)
                t = np.linspace(0, duration, samples, False)
                
                wave = np.zeros(samples)
                for freq in chord:
                    wave += np.sin(freq * t * 2 * np.pi) * (volume / len(chord))
                
                lfo = np.sin(2 * np.pi * 3 * t) * 0.1 + 0.9
                wave *= lfo
                
                fade_len = int(sample_rate * 0.1)
                if len(wave) > fade_len * 2:
                    wave[:fade_len] *= np.linspace(0, 1, fade_len)
                    wave[-fade_len:] *= np.linspace(1, 0, fade_len)
                
                all_samples.extend(wave)
            
            audio = (np.array(all_samples) * 32767).astype(np.int16)
            stereo = np.column_stack((audio, audio))
            self.bgm = pygame.sndarray.make_sound(stereo)
        except:
            self.bgm = None

    def play(self, sound_name):
        if sound_name in self.sounds:
            self.sounds[sound_name].play()
    
    def play_bgm(self):
        if hasattr(self, 'bgm') and self.bgm and not self.bgm_playing:
            self.bgm.play(-1)
            self.bgm_playing = True
    
    def pause_bgm(self):
        if self.bgm_playing and hasattr(self, 'bgm'):
            pygame.mixer.pause()
            self.bgm_playing = False
    
    def resume_bgm(self):
        if not self.bgm_playing and hasattr(self, 'bgm'):
            pygame.mixer.unpause()
            self.bgm_playing = True
    
    def stop_bgm(self):
        if hasattr(self, 'bgm') and self.bgm:
            pygame.mixer.stop()
            self.bgm_playing = False