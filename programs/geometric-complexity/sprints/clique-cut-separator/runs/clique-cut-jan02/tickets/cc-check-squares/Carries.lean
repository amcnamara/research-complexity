import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace SquaresReview

variable {I : Type*} [DecidableEq I] {V : Finset I} {r : ℕ}

/-- Comparing any two single replacements in an m-set kills a zero-sum functional. -/
theorem subset_zero (f : I → ℝ) {m : ℕ} (hm : 0 < m) (hv : m < V.card)
    (hz : ∀ T ⊆ V, T.card = m → ∑ i ∈ T, f i = 0) (x : I) (hx : x ∈ V) :
    f x = 0 := by
  have eq : ∀ y ∈ V, f y = f x := by
    intro y hy
    have size : m - 1 ≤ ((V.erase x).erase y).card :=
      le_trans (by rw [card_erase_of_mem hx]; omega) pred_card_le_card_erase
    obtain ⟨T, sub, len⟩ := exists_subset_card_eq size
    obtain ⟨sub', yT⟩ := subset_erase.mp sub
    obtain ⟨subV, xT⟩ := subset_erase.mp sub'
    have a := hz (insert x T) (insert_subset hx subV) (by rw [card_insert_of_not_mem xT]; omega)
    have b := hz (insert y T) (insert_subset hy subV) (by rw [card_insert_of_not_mem yT]; omega)
    rw [sum_insert xT] at a
    rw [sum_insert yT] at b
    linarith
  obtain ⟨T, sub, len⟩ := exists_subset_card_eq hv.le
  have hh := hz T sub len
  rw [sum_congr rfl (fun i hi => eq i (sub hi)), sum_const, len, nsmul_eq_mul] at hh
  exact (mul_eq_zero.mp hh).resolve_left (by exact_mod_cast hm.ne')

def clique (c : I → I → ℝ) (S : Finset I) := ∑ i ∈ S, ∑ j ∈ S, c i j

theorem add_label (c : I → I → ℝ) (sym : ∀ i j, c i j = c j i)
    (diag : ∀ i, c i i = 0) (x : I) {T : Finset I} (hx : x ∉ T) :
    clique c (insert x T) = clique c T + 2 * ∑ j ∈ T, c x j := by
  unfold clique
  rw [sum_insert hx, sum_insert hx, diag]
  simp_rw [sum_insert hx]
  rw [sum_add_distrib, sum_congr (s₁ := T) rfl (fun i _ => sym i x)]
  ring

/-- Edge versus r-set inclusion has full row rank over the reals for 2 ≤ r ≤ |V|-2. -/
theorem edge_zero (c : I → I → ℝ) (sym : ∀ i j, c i j = c j i)
    (diag : ∀ i, c i i = 0) (hr : 2 ≤ r) (hv : r + 2 ≤ V.card)
    (hz : ∀ T ⊆ V, T.card = r → clique c T = 0)
    (i j : I) (hi : i ∈ V) (hj : j ∈ V) (ne : i ≠ j) : c i j = 0 := by
  have col : ∀ x ∈ V, ∀ y ∈ V, ∀ z ∈ V, z ≠ x → z ≠ y → c x z = c y z := by
    intro x hx y hy z hzV zx zy
    have size : r - 1 < ((V.erase x).erase y).card :=
      lt_of_lt_of_le (by rw [card_erase_of_mem hx]; omega) pred_card_le_card_erase
    have cz : z ∈ (V.erase x).erase y := mem_erase.mpr ⟨zy, mem_erase.mpr ⟨zx, hzV⟩⟩
    refine sub_eq_zero.mp (subset_zero (fun a => c x a - c y a) (by omega) size ?_ z cz)
    intro T sub len
    obtain ⟨sub', yT⟩ := subset_erase.mp sub
    obtain ⟨subV, xT⟩ := subset_erase.mp sub'
    have a := hz (insert x T) (insert_subset hx subV) (by rw [card_insert_of_not_mem xT]; omega)
    have b := hz (insert y T) (insert_subset hy subV) (by rw [card_insert_of_not_mem yT]; omega)
    rw [add_label c sym diag x xT] at a
    rw [add_label c sym diag y yT] at b
    rw [sum_sub_distrib]
    linarith
  have same : ∀ x ∈ V, ∀ y ∈ V, x ≠ y → c x y = c i j := by
    intro x hx y hy xy
    by_cases xj : x = j
    · subst x
      exact (sym j y).trans (col y hy i hi j hj xy ne.symm)
    · exact (sym x y).trans ((col y hy j hj x hx xy xj).trans
        ((sym j x).trans (col x hx i hi j hj (Ne.symm xj) ne.symm)))
  obtain ⟨T, sub, len⟩ := exists_subset_card_eq (show r ≤ V.card by omega)
  have rows : ∀ x ∈ T, ∑ y ∈ T, c x y = ((r-1 : ℕ) : ℝ) * c i j := by
    intro x hx
    rw [← add_sum_erase T (fun y => c x y) hx, diag, zero_add]
    rw [sum_congr rfl (fun y hy => same x (sub hx) y (sub (mem_of_mem_erase hy))
      (ne_of_mem_erase hy).symm), sum_const, nsmul_eq_mul, card_erase_of_mem hx, len]
  have ht := hz T sub len
  unfold clique at ht
  rw [sum_congr rfl rows, sum_const, nsmul_eq_mul, len] at ht
  have rpos : (r : ℝ) ≠ 0 := by exact_mod_cast (show r ≠ 0 by omega)
  have spos : ((r-1 : ℕ) : ℝ) ≠ 0 := by exact_mod_cast (show r-1 ≠ 0 by omega)
  exact (mul_eq_zero.mp ((mul_eq_zero.mp ht).resolve_left rpos)).resolve_left spos

/-- A single edge admits both zero names and all the carry names of one.
Their coefficient constraints determine an arbitrary linear test on that edge. -/
theorem carry {w : ℕ} (u v : ℕ → ℝ)
    (cancel : ∀ b < w, u b + v b = 0)
    (unit : ∀ b < w, u b + ∑ t ∈ range b, v t = u 0) :
    ∀ b < w, u b = 2^b * u 0 := by
  intro b hb
  induction b with
  | zero => simp
  | succ b ih =>
    have bl : b < w := by omega
    have ht := unit (b + 1) hb
    rw [sum_range_succ] at ht
    rw [pow_succ]
    linarith [unit b bl, cancel b bl, ih bl]

/-- B lists the set bits of M. The first two hypotheses about names come
from zero and the re-encodings of a reading of one. Pure names account
for the last hypothesis. Edges are counted in both orientations. -/
theorem annihilator {w : ℕ} (B : Finset ℕ) (bits : ∀ b ∈ B, b < w)
    (mass : ∑ b ∈ B, (2 : ℝ)^b ≠ 0) (hr : 2 ≤ r) (hv : r + 2 ≤ V.card)
    (u v : I → I → ℕ → ℝ)
    (sym : ∀ i j b, u i j b = u j i b) (diag : ∀ i b, u i i b = 0)
    (cancel : ∀ i ∈ V, ∀ j ∈ V, i ≠ j → ∀ b < w, u i j b + v i j b = 0)
    (unit : ∀ i ∈ V, ∀ j ∈ V, i ≠ j → ∀ b < w,
      u i j b + ∑ t ∈ range b, v i j t = u i j 0)
    (pure : ∀ S ⊆ V, S.card = r → clique (fun i j => ∑ b ∈ B, u i j b) S = 0)
    (i j : I) (hi : i ∈ V) (hj : j ∈ V) (ne : i ≠ j) :
    ∀ b < w, u i j b = 0 ∧ v i j b = 0 := by
  have h := edge_zero (fun x y => ∑ b ∈ B, u x y b)
    (fun x y => sum_congr rfl (fun b _ => sym x y b))
    (fun x => sum_eq_zero (fun b _ => diag x b)) hr hv pure i j hi hj ne
  have law := carry (u i j) (v i j) (cancel i hi j hj ne) (unit i hi j hj ne)
  change ∑ b ∈ B, u i j b = 0 at h
  rw [sum_congr rfl (fun b hb => law b (bits b hb)), ← sum_mul] at h
  have h0 := (mul_eq_zero.mp h).resolve_left mass
  intro b hb
  have hu := law b hb
  rw [h0, mul_zero] at hu
  exact ⟨hu, by linarith [cancel i hi j hj ne b hb]⟩

#print axioms subset_zero
#print axioms edge_zero
#print axioms carry
#print axioms annihilator
end SquaresReview
