import Uniform

/-! A positive-test budget that cannot separate by thresholding a list
admits one pair of laws for all tests, with the indicated orientation. -/

namespace GuardCheck
open Real Finset MeanCheck

variable {H X Y : Type}

def count (f : H → X → ℕ) (hs : List H) (x : X) : ℕ :=
  (hs.map (fun h => f h x)).sum

private lemma unsum (f : H → X → ℕ) (g : H → Y → ℕ) (hs : List H) (x : X) (y : Y) :
    total (fun h i => (f h i.1 : ℝ) - g h i.2) hs (x,y) =
      (count f hs x : ℝ) - count g hs y := by
  induction hs with
  | nil => simp [total, count]
  | cons h hs ih =>
    simp only [total, count, List.map_cons, List.sum_cons, Nat.cast_add] at *
    rw [ih]
    ring

/-- The obstruction is to an exact threshold, even with repetitions. -/
theorem common [Fintype X] [Fintype Y] [Nonempty X] [Nonempty Y]
    (f : H → X → ℕ) (g : H → Y → ℕ)
    (hf : ∀ h x, f h x ≤ 1) (hg : ∀ h y, g h y ≤ 1)
    (r : ℝ) (hr : 0 < r) (upper : r ≤ 1) (P N : ℕ)
    (size : Fintype.card (X × Y) ≤ 4^P)
    (samples : 64*((P : ℝ)+1) ≤ N * r^2)
    (hard : ∀ hs : List H, hs.length = N → ∀ t : ℕ,
      (∀ x, t ≤ count f hs x) → ∃ y, t ≤ count g hs y) :
    ∃ p q, Law p ∧ Law q ∧ ∀ h,
      (∑ x, p x * f h x) - (∑ y, q y * g h y) ≤ r := by
  classical
  let L := fun (h : H) x => (f h x : ℝ)
  let R := fun (h : H) y => (g h y : ℝ)
  by_contra no
  have play : ∀ p q, Law p → Law q →
      ∃ h, r ≤ (∑ x, p x * L h x) - ∑ y, q y * R h y := by
    intro p q hp hq
    by_contra fail
    apply no
    refine ⟨p, q, hp, hq, fun h => le_of_not_gt fun bad => ?_⟩
    exact fail ⟨h, bad.le⟩
  have bound (h x y) : |L h x - R h y| ≤ 1 := by
    have a : (f h x : ℝ) ≤ 1 := by exact_mod_cast hf h x
    have b : (g h y : ℝ) ≤ 1 := by exact_mod_cast hg h y
    unfold L R
    rw [abs_le]
    constructor <;> linarith [Nat.cast_nonneg (α := ℝ) (f h x), Nat.cast_nonneg (α := ℝ) (g h y)]
  have enough : (Fintype.card (X × Y) : ℝ) < exp (N * (r^2/32)) := by
    have two : 2 ≤ exp 1 := by linarith [add_one_le_exp 1]
    have four : 4 ≤ exp 2 := by
      rw [show (2 : ℝ) = 1 + 1 by norm_num, exp_add]
      nlinarith
    calc
      _ ≤ (4 : ℝ)^P := by exact_mod_cast size
      _ ≤ (exp 2)^P := pow_le_pow_left₀ (by norm_num) four _
      _ = exp ((P : ℝ) * 2) := (exp_nat_mul 2 P).symm
      _ < _ := exp_lt_exp.mpr (by linarith only [samples])
  obtain ⟨hs, len, gap⟩ := uniform_list L R r hr upper bound play N enough
  obtain ⟨x, _, least⟩ := exists_min_image univ (count f hs) univ_nonempty
  obtain ⟨y, hy⟩ := hard hs len (count f hs x) (fun z => least z (mem_univ z))
  have pos := gap x y
  unfold L R at pos
  rw [unsum] at pos
  have le : (count f hs x : ℝ) ≤ count g hs y := by exact_mod_cast hy
  linarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) N) (half_pos hr).le]

#print axioms common

end GuardCheck
