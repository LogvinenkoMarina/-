import pandas as pd
import os


class DataManager:
    """Класс для управления данными предприятия"""

    def __init__(self):
        self.df = None
        self.filepath = None

    def load_data(self, filepath):
        """Загрузка данных из CSV файла"""
        try:
            self.df = pd.read_csv(filepath)
            self.filepath = filepath
            return True, f"Загружено {len(self.df)} записей"
        except Exception as e:
            return False, f"Ошибка загрузки: {e}"

    def get_data(self):
        """Получение данных"""
        return self.df

    def get_data_info(self):
        """Информация о данных"""
        if self.df is None:
            return "Данные не загружены"

        info = f"Всего записей: {len(self.df)}\n"
        info += f"Колонки: {', '.join(self.df.columns)}\n\n"
        info += "Первые 5 строк:\n"
        info += self.df.head().to_string()
        return info

    def get_features_target(self):
        """Подготовка признаков и целевой переменной для прогноза"""
        if self.df is None:
            return None, None

        X = self.df[['stainless_steel_price', 'sensor_module_price',
                     'production_line_automation_level', 'avg_engineer_certification']]
        y = self.df['monthly_med_equipment_production']
        return X, y