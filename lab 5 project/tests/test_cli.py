"""Интеграционные тесты CLI через subprocess.""" 
import subprocess 
import sys 
from pathlib import Path 
import pytest 
ROOT = Path(__file__).resolve().parent.parent 
MAIN = ROOT / "main.py" 
  
 
  
def run_cli(*args: str) -> subprocess.CompletedProcess: 
    """Запустить main.py с аргументами и вернуть результат.""" 
    return subprocess.run(
        [sys.executable, str(MAIN), *args], 
        capture_output=True, 
        text=True, 
        cwd=ROOT, 
        timeout=30, 
    ) 
  
  
class TestCLI: 
    def test_runs_successfully(self): 
        r = run_cli("--kind", "sine", "--n", "20", "--window", "3", "--seed", "1") 
        assert r.returncode == 0, r.stderr 
        assert "Среднее" in r.stdout 
        assert "SMA" in r.stdout 
  
    def test_all_kinds_work(self): 
        for kind in ("random", "sine", "trend"): 
            r = run_cli("--kind", kind, "--n", "10") 
            assert r.returncode == 0, f"{kind}: {r.stderr}" 
  
    def test_defaults_work(self): 
        r = run_cli() 
        assert r.returncode == 0 
  
    def test_invalid_kind_fails(self): 
        r = run_cli("--kind", "foo") 
        assert r.returncode != 0 
  
    def test_invalid_n_fails_gracefully(self): 
        r = run_cli("--n", "-5") 
        assert r.returncode == 1 
        assert "Ошибка" in r.stderr 
  
    def test_benchmark_flag(self): 
        r = run_cli("--kind", "random", "--n", "50", "--window", "5", "--benchmark") 
        assert r.returncode == 0, r.stderr 
        assert "list" in r.stdout and "deque" in r.stdout 
        
    def test_variant5_cli_output_and_invalid_flag(self):
        # --- 1. Проверка корректного запуска с новым типом ряда ---
        # Запускаем main.py с нашим новым типом int_random
        r = run_cli("--kind", "int_random", "--n", "10")
        
        # Программа должна отработать успешно
        assert r.returncode == 0, f"Ошибка при запуске: {r.stderr}"
        
        # Проверяем, что вывелся наш новый показатель (количество знаков)
        assert "Отрицательных:" in r.stdout
        assert "Нулевых:" in r.stdout
        assert "Положительных:" in r.stdout

        # --- 2. Проверка некорректного флага ---
        # Передаем несуществующий тип ряда
        invalid_r = run_cli("--kind", "bad_kind", "--n", "10")
        
        # Программа должна завершиться с ошибкой (код возврата не равен 0)
        assert invalid_r.returncode != 0    
    
  
  
class TestCLIIO: 
    """Тесты расширения --save / --load.""" 
  
    def test_save_then_load(self, tmp_path: Path): 
        pytest.importorskip("num_series.io_json") 
        path = tmp_path / "series.json" 
        r1 = run_cli("--kind", "sine", "--n", "10", "--save", str(path)) 
        assert r1.returncode == 0, r1.stderr 
        assert path.exists() 
  
        r2 = run_cli("--load", str(path), "--window", "3") 
        assert r2.returncode == 0, r2.stderr 
  
    def test_load_missing_file_fails(self, tmp_path: Path):
        pytest.importorskip("num_series.io_json") 
        r = run_cli("--load", str(tmp_path / "nope.json")) 
        assert r.returncode == 1 