import Pointers

/-! Signed sums at one reporting label and one possible decoded answer.
Only the sum is supported on valid answers. -/

namespace Decoding
open Residual Pointers Finset
open scoped Classical

variable {t : ℕ} {A C : Finset (Fin t)} {w d : Tag t}
variable {I : Type} [Fintype I]

/-- Each term sees the same observation tag w and one further tag of its own. -/
def Pieces (A C : Finset (Fin t)) (w : Tag t) (z : I → Tag t)
    (g : I → Input t → ℤ) (f : Input t → ℤ) : Prop :=
  (∀ i, ∃ S, S.card + 2 < A.card ∧ S.card + 2 < C.card ∧ Reads w (z i) S (g i)) ∧
  ∀ x, f x = ∑ i, g i x

variable {z : I → Tag t} {g : I → Input t → ℤ} {f : Input t → ℤ}

theorem mixed (hd : Disjoint A C) (h : Pieces A C w z g f)
    {u v : Tag t} (hu : u ≠ w) (hv : v ≠ w) (ne : u ≠ v)
    (k : Input t → ℤ) (hk : ∀ x y, readAt x w = readAt y w → k x = k y) :
    ∑ x, H A u x * H C v x * (k x * f x) = 0 := by
  simp_rw [h.2, mul_sum]
  rw [sum_comm]
  apply sum_eq_zero
  intro i _
  obtain ⟨S,ha,hc,hr⟩ := h.1 i
  have hkg : Reads w (z i) S (fun x => k x * g i x) := by
    intro x y hw hz hs
    exact congrArg₂ (· * ·) (hk x y hw) (hr x y hw hz hs)
  by_cases e : v = z i
  · have hn : u ∉ ({w,z i} : Finset (Tag t)) := by simp [hu, ← e, ne]
    exact outside hd ha hn v hkg
  · have hn : v ∉ ({w,z i} : Finset (Tag t)) := by simp [hv, e]
    simp_rw [mul_comm (H A u _) (H C v _)]
    exact outside hd.symm hc hn u hkg

/-- On a valid d the constant and every singleton in D cancel. -/
theorem remove_answer (A C : Finset (Fin t)) {x : Input t} (h : Valid x d)
    {U : Finset (Tag t)} (hn : d ∉ U) :
    D A C (insert d U) x = ∑ u ∈ U, ∑ v ∈ U, pair A C (u,v) x := by
  have row : (∑ v ∈ U, pair A C (d,v) x) = ∑ v ∈ U, H C v x := by
    apply sum_congr rfl
    intro v hv
    have ne : d ≠ v := fun e => hn (e.symm ▸ hv)
    simp [pair, ne, permitted h]
  have col : (∑ u ∈ U, pair A C (u,d) x) = ∑ u ∈ U, H A u x := by
    apply sum_congr rfl
    intro u hu
    have ne : u ≠ d := fun e => hn (e ▸ hu)
    simp [pair, ne, permitted h]
  simp only [D, sum_product, sum_insert hn, sum_add_distrib, row, col, permitted h]
  have diag : pair A C (d,d) x = 0 := by simp [pair]
  rw [diag]
  omega

/-- The extra factor at the common tag can be absorbed by every summand. -/
theorem transfer (hd : Disjoint A C) (h : Pieces A C w z g f)
    (valid : ∀ x, f x ≠ 0 → Valid x d) :
    ∑ x, D A C univ x * f x = 0 := by
  let U := (univ : Finset (Tag t)).erase d
  have hp (x : Input t) : D A C univ x * f x =
      ∑ u ∈ U, ∑ v ∈ U, pair A C (u,v) x * f x := by
    by_cases e : f x = 0
    · simp [e]
    have eq := remove_answer A C (valid x e) (U := U) (by simp [U])
    have he : insert d U = univ := insert_erase (mem_univ d)
    rw [he] at eq
    simp only [eq, sum_mul]
  simp_rw [hp]
  rw [sum_comm]
  apply sum_eq_zero
  intro u hu
  rw [sum_comm]
  apply sum_eq_zero
  intro v hv
  by_cases e : u = v
  · simp [pair,e]
  simp only [pair, if_neg e]
  by_cases a : u = w
  · subst u
    have z0 := mixed hd h (Ne.symm (mem_erase.mp hu).1) (Ne.symm e)
      (Ne.symm (mem_erase.mp hv).1) (H A w) (by intro x y hw; simp [H, hw])
    rw [← z0]
    apply sum_congr rfl
    intro x _
    by_cases b : f x = 0
    · simp [b]
    rw [permitted (valid x b), one_mul, mul_comm (H A w x), mul_assoc]
  by_cases b : v = w
  · subst v
    have z0 := mixed hd h a (Ne.symm (mem_erase.mp hv).1)
      (mem_erase.mp hu).1 (H C w) (by intro x y hw; simp [H, hw])
    rw [← z0]
    apply sum_congr rfl
    intro x _
    by_cases c : f x = 0
    · simp [c]
    rw [permitted (valid x c), mul_one, mul_assoc]
  simpa only [one_mul] using mixed hd h a b e (fun _ => 1) (by intros; rfl)

#print axioms Decoding.transfer
end Decoding
