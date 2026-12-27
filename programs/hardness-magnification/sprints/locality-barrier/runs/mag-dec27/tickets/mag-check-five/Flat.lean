import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Ring

/-! Large monochromatic affine subspaces through most inputs.
In an elementary abelian 2-group a finite additive set containing zero
and of size 2^k is a binary subspace of dimension k. -/

namespace FlatReview
open Finset
variable {V : Type} [AddCommGroup V] [DecidableEq V]

def Space (H : Finset V) : Prop :=
  0 ∈ H ∧ ∀ x ∈ H, ∀ y ∈ H, x + y ∈ H

def Stable (A H : Finset V) : Prop :=
  ∀ x ∈ A, ∀ y ∈ H, x + y ∈ A

def overlap (A : Finset V) (d : V) : Finset V :=
  A.filter (fun x => x + d ∈ A)

variable [Fintype V]

lemma total (A : Finset V) :
    ∑ d : V, (overlap A d).card = A.card * A.card := by
  have row (x : V) : (univ.filter fun d : V => x + d ∈ A).card = A.card := by
    apply card_bij (fun d _ => x + d)
    · exact fun _ h => (mem_filter.mp h).2
    · exact fun _ _ _ _ h => add_left_cancel h
    · intro y hy
      refine ⟨y - x, mem_filter.mpr ⟨mem_univ _, ?_⟩, ?_⟩
      · simpa using hy
      · simp
  calc
    _ = ∑ d : V, ∑ x ∈ A, if x + d ∈ A then 1 else (0 : ℕ) := by
      simp only [overlap, sum_boole, Nat.cast_id]
    _ = ∑ x ∈ A, A.card := by
      rw [sum_comm]
      simp only [sum_boole, Nat.cast_id, row]
    _ = _ := by simp

/-- A direction outside the current space keeps at least reciprocal
density 1/(2*c*c) when the ambient group is large enough. -/
lemma direction (A H : Finset V) (c : ℕ)
    (dense : Fintype.card V ≤ c * A.card)
    (room : 2 * c * c * H.card < Fintype.card V) :
    ∃ d ∉ H, Fintype.card V ≤ 2 * c * c * (overlap A d).card := by
  classical
  let N := Fintype.card V
  let b := 2 * c * c
  by_contra! fail
  have cap (d : V) :
      b * (overlap A d).card ≤ (if d ∈ H then b * N else 0) + N := by
    by_cases hd : d ∈ H
    · rw [if_pos hd]
      exact le_trans (Nat.mul_le_mul_left b (card_le_univ _)) (Nat.le_add_right _ _)
    · rw [if_neg hd, zero_add]
      exact (fail d hd).le
  have upper := sum_le_sum (s := univ) (fun d _ => cap d)
  rw [← mul_sum, total, sum_add_distrib, ← sum_filter, sum_const, sum_const,
    filter_mem_eq_inter, univ_inter, card_univ, nsmul_eq_mul, nsmul_eq_mul, Nat.cast_id, Nat.cast_id] at upper
  have lower : N * N ≤ c * A.card * (c * A.card) := Nat.mul_le_mul dense dense
  have growth : b * H.card * N < N * N :=
    Nat.mul_lt_mul_of_pos_right room (Nat.zero_lt_of_lt room)
  have absurdBound : 2 * (N * N) < 2 * (N * N) := calc
    _ ≤ 2 * (c * A.card * (c * A.card)) := Nat.mul_le_mul_left 2 lower
    _ = b * (A.card * A.card) := by dsimp [b]; ring
    _ ≤ H.card * (b * N) + N * N := upper
    _ = b * H.card * N + N * N := by ring
    _ < N * N + N * N := Nat.add_lt_add_right growth _
    _ = _ := by ring
  exact Nat.lt_irrefl _ absurdBound

omit [Fintype V] in
lemma double (exp : ∀ x : V, x + x = 0) (A H : Finset V) (space : Space H)
    (stable : Stable A H) (d : V) (fresh : d ∉ H) :
    ∃ K : Finset V, Space K ∧ K.card = 2 * H.card ∧ Stable (overlap A d) K := by
  let T := H.image (fun x => x + d)
  have apart : Disjoint H T := by
    rw [disjoint_left]
    intro x hx ht
    obtain ⟨y, hy, rfl⟩ := mem_image.mp ht
    apply fresh
    simpa only [← add_assoc, exp, zero_add] using space.2 y hy (y + d) hx
  have translate : T.card = H.card :=
    card_image_of_injective _ (fun _ _ eq => add_right_cancel eq)
  have inside (x : V) (hx : x ∈ H) : x + d ∈ T := mem_image_of_mem _ hx
  refine ⟨H ∪ T, ⟨mem_union_left _ space.1, ?_⟩, ?_, ?_⟩
  · intro x hx y hy
    rcases mem_union.mp hx with hx | hx <;> rcases mem_union.mp hy with hy | hy
    · exact mem_union_left _ (space.2 x hx y hy)
    · obtain ⟨v, hv, rfl⟩ := mem_image.mp hy
      rw [← add_assoc]
      exact mem_union_right _ (inside _ (space.2 x hx v hv))
    · obtain ⟨u, hu, rfl⟩ := mem_image.mp hx
      rw [add_right_comm]
      exact mem_union_right _ (inside _ (space.2 u hu y hy))
    · obtain ⟨u, hu, rfl⟩ := mem_image.mp hx
      obtain ⟨v, hv, rfl⟩ := mem_image.mp hy
      rw [add_add_add_comm, exp, add_zero]
      exact mem_union_left _ (space.2 u hu v hv)
  · rw [card_union_of_disjoint apart, translate, two_mul]
  · intro x hx y hy
    obtain ⟨h, hd⟩ := mem_filter.mp hx
    rcases mem_union.mp hy with hy | hy
    · exact mem_filter.mpr ⟨stable x h y hy,
        by rw [add_right_comm]; exact stable _ hd _ hy⟩
    · obtain ⟨u, hu, rfl⟩ := mem_image.mp hy
      apply mem_filter.mpr
      constructor
      · rw [← add_assoc, add_right_comm]
        exact stable _ hd _ hu
      · rw [← add_assoc, add_assoc (x + u), exp, add_zero]
        exact stable x h u hu

/-- A sufficient lower bound on the ambient cardinality, given reciprocal
density c, current space size h and r remaining doubling steps. -/
def cutoff (c h : ℕ) : ℕ → ℕ
  | 0 => 0
  | r + 1 => max (2 * c * c * h) (cutoff (2 * c * c) (2 * h) r)

theorem grow (exp : ∀ x : V, x + x = 0) (A H : Finset V) (c r : ℕ)
    (space : Space H) (stable : Stable A H)
    (dense : Fintype.card V ≤ c * A.card)
    (room : cutoff c H.card r < Fintype.card V) :
    ∃ (x : V) (K : Finset V), x ∈ A ∧ Space K ∧ K.card = 2^r * H.card ∧
      ∀ k ∈ K, x + k ∈ A := by
  induction r generalizing A H c with
  | zero =>
    have pos : 0 < A.card := by
      by_contra! le
      rw [Nat.eq_zero_of_le_zero le, mul_zero] at dense
      exact (not_lt.mpr dense) (Fintype.card_pos (α := V))
    obtain ⟨x, hx⟩ := card_pos.mp pos
    exact ⟨x, H, hx, space, by simp, stable x hx⟩
  | succ r ih =>
    rw [cutoff, max_lt_iff] at room
    obtain ⟨d, hd, keep⟩ := direction A H c dense room.1
    obtain ⟨K, hK, size, inv⟩ := double exp A H space stable d hd
    obtain ⟨x, L, hx, hL, sz, inside⟩ :=
      ih (overlap A d) K (2*c*c) hK inv keep (by rw [size]; exact room.2)
    refine ⟨x, L, (mem_filter.mp hx).1, hL, ?_, fun k hk => (mem_filter.mp (inside k hk)).1⟩
    rw [sz, size, pow_succ, Nat.mul_assoc]

theorem denseFlat (exp : ∀ x : V, x + x = 0) (A : Finset V) (c r : ℕ)
    (dense : Fintype.card V ≤ c * A.card)
    (room : cutoff c 1 r < Fintype.card V) :
    ∃ (x : V) (H : Finset V), x ∈ A ∧ Space H ∧ H.card = 2^r ∧
      ∀ h ∈ H, x + h ∈ A := by
  have space : Space ({0} : Finset V) := by simp [Space]
  have stable : Stable A {0} := by simp [Stable]
  simpa using grow exp A {0} c r space stable dense (by simpa using room)

omit [Fintype V] in
def Good {C : Type} (f : V → C) (r : ℕ) (x : V) : Prop :=
  ∃ H : Finset V, Space H ∧ H.card = 2^r ∧ ∀ h ∈ H, f (x + h) = f x

/-- Among points lacking a monochromatic r-flat through them, each color
has density below 1/c. In particular take c much larger than four for a
two-bit observation. -/
theorem almostAll {C : Type} [Fintype C] (exp : ∀ x : V, x + x = 0)
    (f : V → C) (c r : ℕ) (room : cutoff c 1 r < Fintype.card V)
    (bad : Finset V) (fails : ∀ x ∈ bad, ¬ Good f r x) :
    c * bad.card ≤ Fintype.card C * Fintype.card V := by
  classical
  let A := fun z : C => bad.filter (fun x => f x = z)
  have small (z : C) : c * (A z).card ≤ Fintype.card V := by
    by_contra! big
    obtain ⟨x, H, hx, sp, size, inside⟩ := denseFlat exp (A z) c r big.le room
    obtain ⟨xb, color⟩ := mem_filter.mp hx
    apply fails x xb
    exact ⟨H, sp, size, fun h hh => (mem_filter.mp (inside h hh)).2.trans color.symm⟩
  have count : ∑ z : C, (A z).card = bad.card := by
    calc
      _ = ∑ z : C, ∑ x ∈ bad, if f x = z then 1 else (0 : ℕ) := by
        simp only [A, sum_boole, Nat.cast_id]
      _ = _ := by rw [sum_comm]; simp
  have totalBound := sum_le_sum (s := univ) fun z _ => small z
  rw [← mul_sum, count, sum_const, card_univ, nsmul_eq_mul, Nat.cast_id] at totalBound
  exact totalBound

omit [Fintype V] [DecidableEq V] in
/-- Translate each nonempty answer class into the class at the accepted
base. The implication 'translate' is immediate for affine answers. -/
theorem fiberBound {I C : Type} [Fintype C] (H : Finset V) (space : Space H)
    (encode : V → I) (inj : Set.InjOn encode (↑H : Set V)) (F : I → C) (Y : Finset I)
    (yes : ∀ i, F i = F (encode 0) → i ∈ Y)
    (translate : ∀ u ∈ H, ∀ v ∈ H, F (encode u) = F (encode v) →
      F (encode (u + v)) = F (encode 0)) :
    H.card ≤ Fintype.card C * Y.card := by
  classical
  let A := fun z : C => H.filter (fun u => F (encode u) = z)
  have small (z : C) : (A z).card ≤ Y.card := by
    by_cases ne : (A z).Nonempty
    · obtain ⟨v,hv⟩ := ne
      obtain ⟨vin,veq⟩ := mem_filter.mp hv
      apply card_le_card_of_injOn (fun u => encode (v + u))
      · intro u hu
        obtain ⟨uin,ueq⟩ := mem_filter.mp hu
        exact yes _ (translate v vin u uin (veq.trans ueq.symm))
      · intro u hu w hw eq
        exact add_left_cancel (inj (space.2 v vin u (mem_filter.mp hu).1)
          (space.2 v vin w (mem_filter.mp hw).1) eq)
    · rw [not_nonempty_iff_eq_empty.mp ne, card_empty]
      exact Nat.zero_le _
  have count : ∑ z : C, (A z).card = H.card := by
    calc
      _ = ∑ z : C, ∑ u ∈ H, if F (encode u) = z then 1 else (0 : ℕ) := by
        simp only [A, sum_boole, Nat.cast_id]
      _ = _ := by rw [sum_comm]; simp
  have bound := sum_le_sum (s := univ) fun z _ => small z
  rw [count, sum_const, card_univ, nsmul_eq_mul, Nat.cast_id] at bound
  exact bound

#print axioms fiberBound
#print axioms denseFlat
#print axioms almostAll

end FlatReview
