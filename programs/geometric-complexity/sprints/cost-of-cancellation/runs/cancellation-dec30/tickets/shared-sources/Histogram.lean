import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SharedSources

def code (K : ℕ) : List ℕ → ℕ
  | [] => 0
  | d :: ds => d + K * code K ds

/-- Both sides of the histogram check are padded to the same last
power, including the unused positions of the distinguished column. -/
theorem sameHistogram {K : ℕ} (pos : 0 < K) (x y : List ℕ)
    (len : x.length = y.length)
    (small : ∀ d ∈ x, d < K) (small' : ∀ d ∈ y, d < K)
    (agree : code K x = code K y) : x = y := by
  induction x generalizing y with
  | nil => cases y <;> simp_all
  | cons a as ih =>
    cases y with
    | nil => simp at len
    | cons b bs =>
      have ha := small a (by simp)
      have hb := small' b (by simp)
      simp only [code] at agree
      have top := congrArg (fun n => n % K) agree
      simp only [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb] at top
      subst b
      have rest := Nat.eq_of_mul_eq_mul_left pos (Nat.add_left_cancel agree)
      have ind := ih bs (by simpa using len)
        (fun d hd => small d (List.mem_cons_of_mem _ hd))
        (fun d hd => small' d (List.mem_cons_of_mem _ hd)) rest
      rw [ind]

/-- A small violation forces strictly saturated digit tests. -/
theorem saturation (x e : ℝ) (pos : 0 < e)
    (valid : min (max (x+e/4) 0) (max (e/4-x) 0) < e/8) :
    (4*(x+e/8) < 0 ∧ min e (max (4*(x+e/8)) 0) = 0) ∨
    (e < 4*(x+e/8) ∧ min e (max (4*(x+e/8)) 0) = e) := by
  by_cases neg : x < -e/8
  · left
    have a : 4*(x+e/8) < 0 := by linarith
    exact ⟨a, by rw [max_eq_right a.le, min_eq_right pos.le]⟩
  · right
    have a : e < 4*(x+e/8) := by
      rcases min_lt_iff.mp valid with z | z
      · linarith [(le_max_left _ _).trans_lt z]
      · linarith [(le_max_left _ _).trans_lt z]
    exact ⟨a, min_eq_left (a.le.trans (le_max_left _ _))⟩

#print axioms sameHistogram
#print axioms saturation
end SharedSources
