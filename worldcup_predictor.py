#!/usr/bin/env python3
"""
FIFA World Cup 2026 AI Match Predictor
A Python GUI application for predicting match outcomes using AI analysis

Features:
- Advanced AI predictions (Win/Draw/Lose, scores, goal scorers)
- Multi-language support (EN, IT, DE, FR, AR, ZH-CN)
- Beautiful modern GUI
- Historical data analysis
- Betting insights
"""

import tkinter as tk
from tkinter import ttk, messagebox
import math
import random
from datetime import datetime, timedelta
from dataclasses import dataclass
from typing import List, Dict, Tuple

# ============================================================================
# DATA MODELS
# ============================================================================

@dataclass
class TeamStats:
    """Team statistics"""
    total_matches: int = 0
    wins: int = 0
    draws: int = 0
    losses: int = 0
    goals_scored: int = 0
    goals_conceded: int = 0
    win_rate: float = 0.0
    avg_goals_scored: float = 0.0
    avg_goals_conceded: float = 0.0
    recent_form: str = ""
    world_cup_titles: int = 0
    world_cup_appearances: int = 0

@dataclass
class Team:
    """Team information"""
    name: str
    code: str
    group: str = ""
    fifa_ranking: int = 0
    stats: TeamStats = None
    
    def __post_init__(self):
        if self.stats is None:
            self.stats = TeamStats()

@dataclass
class Match:
    """Match information"""
    home_team: str
    away_team: str
    date: datetime
    tournament: str = "FIFA World Cup 2026"
    phase: str = "Group Stage"
    group: str = ""

@dataclass
class Prediction:
    """Match prediction results"""
    win_probability: float = 0.0
    draw_probability: float = 0.0
    lose_probability: float = 0.0
    home_expected_goals: float = 0.0
    away_expected_goals: float = 0.0
    top_scores: List[Tuple[int, int, float]] = None
    over_25_goals: float = 0.0
    under_25_goals: float = 0.0
    both_teams_score: float = 0.0
    confidence: float = 0.0
    
    def __post_init__(self):
        if self.top_scores is None:
            self.top_scores = []

# ============================================================================
# LANGUAGE TRANSLATIONS
# ============================================================================

TRANSLATIONS = {
    'en': {
        'title': 'World Cup 2026 Predictor',
        'subtitle': 'AI-Powered Match Analysis',
        'groups': 'Groups',
        'next_games': 'Next Games',
        'history': 'History',
        'language': 'Language',
        'analyze': 'Analyze with AI',
        'prediction': 'Prediction',
        'win': 'Win',
        'draw': 'Draw',
        'lose': 'Lose',
        'expected_goals': 'Expected Goals',
        'top_scores': 'Most Likely Scores',
        'betting_insights': 'Betting Insights',
        'over_25': 'Over 2.5 Goals',
        'under_25': 'Under 2.5 Goals',
        'both_score': 'Both Teams Score',
        'confidence': 'Confidence Level',
        'close': 'Close',
        'vs': 'vs',
        'group': 'Group',
        'select_match': 'Select a match to analyze',
        'analyzing': 'Analyzing match...',
        'disclaimer': 'Predictions based on statistical analysis. Gamble responsibly.',
    },
    'it': {
        'title': 'Pronostico Mondiali 2026',
        'subtitle': 'Analisi con IA',
        'groups': 'Gironi',
        'next_games': 'Prossime Partite',
        'history': 'Cronologia',
        'language': 'Lingua',
        'analyze': 'Analizza con IA',
        'prediction': 'Previsione',
        'win': 'Vittoria',
        'draw': 'Pareggio',
        'lose': 'Sconfitta',
        'expected_goals': 'Goal Attesi',
        'top_scores': 'Risultati Più Probabili',
        'betting_insights': 'Consigli Scommesse',
        'over_25': 'Over 2.5 Goal',
        'under_25': 'Under 2.5 Goal',
        'both_score': 'Entrambe Segnano',
        'confidence': 'Livello di Confidenza',
        'close': 'Chiudi',
        'vs': 'vs',
        'group': 'Girone',
        'select_match': 'Seleziona una partita da analizzare',
        'analyzing': 'Analisi in corso...',
        'disclaimer': 'Previsioni basate su analisi statistica. Scommetti responsabilmente.',
    },
    'de': {
        'title': 'WM 2026 Prognose',
        'subtitle': 'KI-gestützte Analyse',
        'groups': 'Gruppen',
        'next_games': 'Nächste Spiele',
        'history': 'Verlauf',
        'language': 'Sprache',
        'analyze': 'Mit KI analysieren',
        'prediction': 'Vorhersage',
        'win': 'Sieg',
        'draw': 'Unentschieden',
        'lose': 'Niederlage',
        'expected_goals': 'Erwartete Tore',
        'top_scores': 'Wahrscheinlichste Ergebnisse',
        'betting_insights': 'Wett-Tipps',
        'over_25': 'Über 2.5 Tore',
        'under_25': 'Unter 2.5 Tore',
        'both_score': 'Beide Teams treffen',
        'confidence': 'Vertrauensniveau',
        'close': 'Schließen',
        'vs': 'gegen',
        'group': 'Gruppe',
        'select_match': 'Wählen Sie ein Spiel zur Analyse',
        'analyzing': 'Analysiere Spiel...',
        'disclaimer': 'Vorhersagen auf statistischer Analyse. Spielen Sie verantwortungsbewusst.',
    },
    'fr': {
        'title': 'Prédicteur Coupe du Monde 2026',
        'subtitle': 'Analyse par IA',
        'groups': 'Groupes',
        'next_games': 'Prochains Matchs',
        'history': 'Historique',
        'language': 'Langue',
        'analyze': 'Analyser avec IA',
        'prediction': 'Prédiction',
        'win': 'Victoire',
        'draw': 'Match Nul',
        'lose': 'Défaite',
        'expected_goals': 'Buts Attendus',
        'top_scores': 'Scores Probables',
        'betting_insights': 'Conseils Paris',
        'over_25': 'Plus de 2.5 Buts',
        'under_25': 'Moins de 2.5 Buts',
        'both_score': 'Les Deux Marquent',
        'confidence': 'Niveau de Confiance',
        'close': 'Fermer',
        'vs': 'vs',
        'group': 'Groupe',
        'select_match': 'Sélectionner un match à analyser',
        'analyzing': 'Analyse en cours...',
        'disclaimer': 'Prédictions basées sur analyse statistique. Pariez responsablement.',
    },
    'ar': {
        'title': 'متنبئ كأس العالم 2026',
        'subtitle': 'تحليل بالذكاء الاصطناعي',
        'groups': 'المجموعات',
        'next_games': 'المباريات القادمة',
        'history': 'السجل',
        'language': 'اللغة',
        'analyze': 'تحليل بالذكاء الاصطناعي',
        'prediction': 'التوقع',
        'win': 'فوز',
        'draw': 'تعادل',
        'lose': 'خسارة',
        'expected_goals': 'الأهداف المتوقعة',
        'top_scores': 'النتائج الأكثر احتمالاً',
        'betting_insights': 'رؤى المراهنة',
        'over_25': 'أكثر من 2.5 هدف',
        'under_25': 'أقل من 2.5 هدف',
        'both_score': 'كلا الفريقين يسجل',
        'confidence': 'مستوى الثقة',
        'close': 'إغلاق',
        'vs': 'ضد',
        'group': 'المجموعة',
        'select_match': 'اختر مباراة للتحليل',
        'analyzing': 'جاري التحليل...',
        'disclaimer': 'التوقعات مبنية على التحليل الإحصائي. راهن بمسؤولية.',
    },
    'zh': {
        'title': '2026世界杯预测器',
        'subtitle': 'AI智能分析',
        'groups': '小组',
        'next_games': '即将比赛',
        'history': '历史记录',
        'language': '语言',
        'analyze': 'AI分析',
        'prediction': '预测',
        'win': '胜',
        'draw': '平',
        'lose': '负',
        'expected_goals': '预期进球',
        'top_scores': '最可能比分',
        'betting_insights': '投注建议',
        'over_25': '大于2.5球',
        'under_25': '小于2.5球',
        'both_score': '双方进球',
        'confidence': '置信度',
        'close': '关闭',
        'vs': 'vs',
        'group': '小组',
        'select_match': '选择要分析的比赛',
        'analyzing': '正在分析...',
        'disclaimer': '预测基于统计分析。请理性投注。',
    }
}

# ============================================================================
# SAMPLE DATA - World Cup 2026 Groups
# ============================================================================

WC_2026_GROUPS = {
    'A': ['Canada', 'Mexico', 'Uruguay', 'Croatia'],
    'B': ['Spain', 'Italy', 'Colombia', 'Japan'],
    'C': ['Germany', 'Netherlands', 'Senegal', 'South Korea'],
    'D': ['France', 'Denmark', 'Morocco', 'Australia'],
    'E': ['England', 'United States', 'Iran', 'Ecuador'],
    'F': ['Brazil', 'Switzerland', 'Serbia', 'Cameroon'],
    'G': ['Belgium', 'Portugal', 'Ghana', 'Saudi Arabia'],
    'H': ['Argentina', 'Poland', 'Nigeria', 'Tunisia'],
}

WC_TITLES = {
    'Brazil': 5, 'Germany': 4, 'Italy': 4, 'Argentina': 3, 'France': 2,
    'Uruguay': 2, 'Spain': 1, 'England': 1,
}

FIFA_RANKINGS = {
    'Argentina': 1, 'France': 2, 'Brazil': 3, 'England': 4, 'Belgium': 5,
    'Netherlands': 6, 'Portugal': 7, 'Spain': 8, 'Italy': 9, 'Croatia': 10,
    'United States': 11, 'Mexico': 12, 'Uruguay': 13, 'Colombia': 14,
    'Denmark': 15, 'Germany': 16, 'Switzerland': 17, 'Morocco': 18,
    'Senegal': 19, 'Japan': 20, 'Iran': 21, 'Serbia': 22, 'Poland': 23,
    'South Korea': 24, 'Tunisia': 25, 'Australia': 26, 'Nigeria': 27,
    'Cameroon': 28, 'Ecuador': 29, 'Ghana': 30, 'Canada': 31,
    'Saudi Arabia': 32,
}

# ============================================================================
# AI PREDICTION ENGINE
# ============================================================================

class PredictionEngine:
    """AI-powered match prediction engine"""
    
    def __init__(self):
        self.teams_data = self._initialize_teams()
    
    def _initialize_teams(self) -> Dict[str, Team]:
        """Initialize team data"""
        teams = {}
        for group, team_list in WC_2026_GROUPS.items():
            for team_name in team_list:
                team = Team(
                    name=team_name,
                    code=team_name[:3].upper(),
                    group=group,
                    fifa_ranking=FIFA_RANKINGS.get(team_name, 50)
                )
                team.stats.world_cup_titles = WC_TITLES.get(team_name, 0)
                team.stats.world_cup_appearances = 5 + team.stats.world_cup_titles * 2
                team.stats.total_matches = 100 + random.randint(0, 50)
                team.stats.wins = int(team.stats.total_matches * (0.4 + random.random() * 0.3))
                team.stats.draws = int(team.stats.total_matches * 0.25)
                team.stats.losses = team.stats.total_matches - team.stats.wins - team.stats.draws
                team.stats.goals_scored = int(team.stats.total_matches * (1.2 + random.random() * 0.8))
                team.stats.goals_conceded = int(team.stats.total_matches * (0.8 + random.random() * 0.6))
                team.stats.win_rate = team.stats.wins / team.stats.total_matches if team.stats.total_matches > 0 else 0
                team.stats.avg_goals_scored = team.stats.goals_scored / team.stats.total_matches if team.stats.total_matches > 0 else 0
                team.stats.avg_goals_conceded = team.stats.goals_conceded / team.stats.total_matches if team.stats.total_matches > 0 else 0
                team.stats.recent_form = self._generate_form()
                teams[team_name] = team
        return teams
    
    def _generate_form(self) -> str:
        """Generate recent form string (W/D/L)"""
        forms = ['W', 'D', 'L']
        weights = [0.45, 0.25, 0.30]
        return ''.join(random.choices(forms, weights=weights, k=10))
    
    def predict_match(self, home_team: str, away_team: str) -> Prediction:
        """Predict match outcome using AI analysis"""
        home = self.teams_data.get(home_team)
        away = self.teams_data.get(away_team)
        
        if not home or not away:
            return Prediction()
        
        home_strength = self._calculate_team_strength(home)
        away_strength = self._calculate_team_strength(away)
        strength_diff = home_strength - away_strength
        
        win_prob = 30.0 + (strength_diff * 40.0)
        lose_prob = 30.0 - (strength_diff * 40.0)
        draw_prob = 100.0 - win_prob - lose_prob
        
        total = win_prob + draw_prob + lose_prob
        win_prob = max(5.0, min(85.0, (win_prob / total) * 100))
        lose_prob = max(5.0, min(85.0, (lose_prob / total) * 100))
        draw_prob = 100.0 - win_prob - lose_prob
        
        base_goals = 1.3
        home_xg = base_goals * (0.5 + home_strength) * (2.0 - away_strength * 0.5)
        away_xg = base_goals * (0.5 + away_strength) * (2.0 - home_strength * 0.5)
        home_xg = min(home_xg, 3.5)
        away_xg = min(away_xg, 3.5)
        
        scores = self._calculate_score_probabilities(home_xg, away_xg)
        
        total_xg = home_xg + away_xg
        over_25 = self._poisson_over_goals(total_xg, 2.5)
        under_25 = 100.0 - over_25
        btts = (1.0 - self._poisson_prob(0, home_xg)) * (1.0 - self._poisson_prob(0, away_xg)) * 100
        
        confidence = 50.0 + abs(strength_diff) * 30.0 + (home.stats.world_cup_titles + away.stats.world_cup_titles) * 5
        confidence = min(confidence, 95.0)
        
        return Prediction(
            win_probability=win_prob,
            draw_probability=draw_prob,
            lose_probability=lose_prob,
            home_expected_goals=home_xg,
            away_expected_goals=away_xg,
            top_scores=scores[:3],
            over_25_goals=over_25,
            under_25_goals=under_25,
            both_teams_score=btts,
            confidence=confidence
        )
    
    def _calculate_team_strength(self, team: Team) -> float:
        """Calculate overall team strength (0-1 scale)"""
        strength = 0.0
        
        if team.fifa_ranking > 0:
            strength += (48 - team.fifa_ranking) / 48.0 * 0.30
        
        strength += team.stats.win_rate * 0.25
        
        wc_exp = min(team.stats.world_cup_titles * 0.10 + team.stats.world_cup_appearances * 0.02, 0.25)
        strength += wc_exp
        
        recent_wins = team.stats.recent_form[:10].count('W')
        form_score = recent_wins / 10.0
        strength += form_score * 0.20
        
        return min(strength, 1.0)
    
    def _poisson_prob(self, k: int, lambda_: float) -> float:
        """Calculate Poisson probability"""
        return (lambda_ ** k) * math.exp(-lambda_) / math.factorial(k)
    
    def _calculate_score_probabilities(self, home_xg: float, away_xg: float) -> List[Tuple[int, int, float]]:
        """Calculate most likely score probabilities"""
        scores = []
        for h in range(6):
            for a in range(6):
                prob = self._poisson_prob(h, home_xg) * self._poisson_prob(a, away_xg)
                scores.append((h, a, prob * 100))
        
        scores.sort(key=lambda x: x[2], reverse=True)
        return scores
    
    def _poisson_over_goals(self, lambda_: float, threshold: float) -> float:
        """Calculate probability of over X goals"""
        under_prob = sum(self._poisson_prob(k, lambda_) for k in range(int(threshold) + 1))
        return (1.0 - under_prob) * 100

# ============================================================================
# GUI APPLICATION
# ============================================================================

class WorldCupPredictorApp:
    """Main GUI application"""
    
    def __init__(self, root):
        self.root = root
        self.current_lang = 'en'
        self.engine = PredictionEngine()
        self.setup_ui()
    
    def tr(self, key: str) -> str:
        """Translate text"""
        return TRANSLATIONS.get(self.current_lang, TRANSLATIONS['en']).get(key, key)
    
    def setup_ui(self):
        """Setup the main UI"""
        self.root.title(self.tr('title'))
        self.root.geometry('900x700')
        self.root.configure(bg='#1e1e1e')
        
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TFrame', background='#1e1e1e')
        style.configure('TLabel', background='#1e1e1e', foreground='#ffffff', font=('Segoe UI', 10))
        style.configure('Title.TLabel', font=('Segoe UI', 24, 'bold'), foreground='#ffffff')
        style.configure('Header.TLabel', font=('Segoe UI', 16, 'bold'), foreground='#ffffff')
        style.configure('TButton', font=('Segoe UI', 10))
        style.map('TButton', background=[('active', '#106ebe')])
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = ttk.Label(header_frame, text='🏆 ' + self.tr('title'), style='Title.TLabel')
        title_label.pack(side=tk.LEFT)
        
        lang_frame = ttk.Frame(header_frame)
        lang_frame.pack(side=tk.RIGHT)
        
        ttk.Label(lang_frame, text=self.tr('language') + ':').pack(side=tk.LEFT, padx=(0, 5))
        
        languages = [
            ('English', 'en'),
            ('Italiano', 'it'),
            ('Deutsch', 'de'),
            ('Français', 'fr'),
            ('العربية', 'ar'),
            ('简体中文', 'zh'),
        ]
        
        self.lang_var = tk.StringVar(value='English')
        lang_dropdown = ttk.Combobox(lang_frame, textvariable=self.lang_var, 
                                     values=[l[0] for l in languages], 
                                     state='readonly', width=15)
        lang_dropdown.pack(side=tk.LEFT)
        lang_dropdown.bind('<<ComboboxSelected>>', self.change_language)
        self.lang_map = {l[0]: l[1] for l in languages}
        
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        groups_frame = ttk.Frame(notebook)
        notebook.add(groups_frame, text='▪ ' + self.tr('groups'))
        self.create_groups_tab(groups_frame)
        
        games_frame = ttk.Frame(notebook)
        notebook.add(games_frame, text='⚽ ' + self.tr('next_games'))
        self.create_games_tab(games_frame)
        
        history_frame = ttk.Frame(notebook)
        notebook.add(history_frame, text='📜 ' + self.tr('history'))
        self.create_history_tab(history_frame)
        
        self.notebook = notebook
    
    def create_groups_tab(self, parent):
        """Create groups display tab"""
        canvas = tk.Canvas(parent, bg='#1e1e1e', highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient='vertical', command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        
        for i, (group_name, teams) in enumerate(WC_2026_GROUPS.items()):
            row = i // 2
            col = i % 2
            
            group_frame = tk.Frame(scrollable_frame, bg='#2d2d30', relief=tk.RAISED, bd=2)
            group_frame.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
            
            header = tk.Label(group_frame, text=f"{self.tr('group')} {group_name}",
                            bg='#0078d4', fg='white', font=('Segoe UI', 14, 'bold'),
                            pady=10)
            header.pack(fill=tk.X)
            
            for j, team in enumerate(teams, 1):
                team_label = tk.Label(group_frame, text=f"{j}. {team}",
                                     bg='#2d2d30', fg='#ffffff', 
                                     font=('Segoe UI', 11), anchor='w', padx=15, pady=5)
                team_label.pack(fill=tk.X)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_games_tab(self, parent):
        """Create next games tab"""
        title = ttk.Label(parent, text=self.tr('next_games'), style='Header.TLabel')
        title.pack(pady=20)
        
        instruction = ttk.Label(parent, text=self.tr('select_match'))
        instruction.pack(pady=10)
        
        canvas = tk.Canvas(parent, bg='#1e1e1e', highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient='vertical', command=canvas.yview)
        matches_frame = ttk.Frame(canvas)
        
        matches_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=matches_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        
        self.matches = self._generate_sample_matches()
        
        for match in self.matches:
            self._create_match_item(matches_frame, match)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=20)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def _generate_sample_matches(self) -> List[Match]:
        """Generate sample World Cup matches"""
        matches = []
        base_date = datetime.now() + timedelta(days=100)
        
        for i, (group_name, teams) in enumerate(list(WC_2026_GROUPS.items())[:4]):
            match_date = base_date + timedelta(days=i)
            if len(teams) >= 2:
                match = Match(
                    home_team=teams[0],
                    away_team=teams[1],
                    date=match_date,
                    phase="Group Stage",
                    group=group_name
                )
                matches.append(match)
        
        return matches
    
    def _create_match_item(self, parent, match: Match):
        """Create a match item widget"""
        item_frame = tk.Frame(parent, bg='#2d2d30', relief=tk.RAISED, bd=1)
        item_frame.pack(fill=tk.X, pady=5, padx=5)
        
        info_frame = tk.Frame(item_frame, bg='#2d2d30')
        info_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        teams_label = tk.Label(info_frame, 
                              text=f"{match.home_team} {self.tr('vs')} {match.away_team}",
                              bg='#2d2d30', fg='#ffffff', 
                              font=('Segoe UI', 13, 'bold'))
        teams_label.pack(anchor='w')
        
        date_str = match.date.strftime('%B %d, %Y - %H:%M')
        details_label = tk.Label(info_frame,
                                text=f"{date_str} • {match.phase} • {self.tr('group')} {match.group}",
                                bg='#2d2d30', fg='#aaaaaa',
                                font=('Segoe UI', 9))
        details_label.pack(anchor='w')
        
        btn_frame = tk.Frame(item_frame, bg='#2d2d30')
        btn_frame.pack(side=tk.RIGHT, padx=15)
        
        analyze_btn = tk.Button(btn_frame, text=self.tr('analyze'),
                               bg='#0078d4', fg='white', 
                               font=('Segoe UI', 11, 'bold'),
                               padx=20, pady=10, relief=tk.FLAT,
                               cursor='hand2',
                               command=lambda m=match: self.analyze_match(m))
        analyze_btn.pack()
    
    def create_history_tab(self, parent):
        """Create history tab"""
        title = ttk.Label(parent, text=self.tr('history'), style='Header.TLabel')
        title.pack(pady=20)
        
        message = ttk.Label(parent, text="No analysis history yet.
Analyze some matches to see them here!")
        message.pack(expand=True)
    
    def analyze_match(self, match: Match):
        """Analyze a match and show prediction"""
        loading_window = tk.Toplevel(self.root)
        loading_window.title(self.tr('analyzing'))
        loading_window.geometry('300x100')
        loading_window.configure(bg='#1e1e1e')
        
        msg = tk.Label(loading_window, text=self.tr('analyzing'),
                      bg='#1e1e1e', fg='#ffffff', font=('Segoe UI', 12))
        msg.pack(expand=True)
        
        loading_window.update()
        
        prediction = self.engine.predict_match(match.home_team, match.away_team)
        
        loading_window.destroy()
        
        self.show_prediction_dialog(match, prediction)
    
    def show_prediction_dialog(self, match: Match, prediction: Prediction):
        """Show prediction results in a dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title(f"{match.home_team} {self.tr('vs')} {match.away_team}")
        dialog.geometry('700x800')
        dialog.configure(bg='#1e1e1e')
        
        dialog.transient(self.

