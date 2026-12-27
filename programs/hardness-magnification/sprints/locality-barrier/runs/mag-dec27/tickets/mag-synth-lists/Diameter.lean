import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! A double count for the sharp upper bound. It proves the needed
specialization of the coset estimate without real-valued characters. -/

namespace ListDiameter

open Finset

abbrev Word (E : Type) := E → Bool

variable {E : Type} [Fintype E]

def diff (x y : Word E) := univ.filter fun i => x i ≠ y i

def off (x y z : Word E) := univ.filter fun i => x i ≠ y i ∧ y i = z i

def support (v : Word E) := univ.filter fun i => v i = true

def add (x y : Word E) : Word E := fun i => xor (x i) (y i)

theorem outside (x y z : Word E)
    (hy : (diff x y).card ≤ (diff y z).card)
    (hz : (diff x z).card ≤ (diff y z).card) :
    (off x y z).card ≤ (diff y z).card / 2 := by
  have identity : 2 * (off x y z).card + (diff y z).card =
      (diff x y).card + (diff x z).card := by
    simp only [off, diff, card_filter, mul_sum, ← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    cases x i <;> cases y i <;> cases z i <;> decide
  omega

variable [DecidableEq E] (A : ℕ) [NeZero A]

/-- Zero marks a coordinate. -/
def masks (s : Finset E) : Finset (E → Fin A) :=
  Fintype.piFinset fun i => if i ∈ s then {0} else univ

lemma allowed (s : Finset E) (m : E → Fin A) :
    m ∈ masks A s ↔ ∀ i ∈ s, m i = 0 := by
  rw [masks, Fintype.mem_piFinset]
  constructor
  · intro h i hi
    simpa [hi] using h i
  · intro h i
    by_cases hi : i ∈ s
    · simp [hi, h i hi]
    · simp [hi]

lemma numMasks (s : Finset E) :
    (masks A s).card = A ^ (Fintype.card E - s.card) := by
  rw [masks, Fintype.card_piFinset]
  have hc : (univ.filter fun i => i ∉ s) = sᶜ := by ext; simp
  simp only [apply_ite Finset.card, card_singleton, card_univ, Fintype.card_fin]
  rw [prod_ite (fun _ => 1) (fun _ => A)]
  simp [hc, prod_const, card_compl]

/-- Each word of weight w has A^(N-w) compatible masks. -/
lemma incidences (U : Finset (Word E)) (P : Word E → Finset E) :
    ∑ x ∈ U, A ^ (Fintype.card E - (P x).card) =
      ∑ m : E → Fin A, (U.filter fun x => m ∈ masks A (P x)).card := by
  simp only [← numMasks A, card_filter]
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  simp

/-- In a fixed inside pattern, translate by any feasible member. Each
translated difference is supported inside the same mark set. -/
theorem weighted (U K : Finset (Word E)) (y z : Word E)
    (common : ∀ x ∈ U, ∀ w ∈ U, ∀ i ∈ diff y z, x i = w i)
    (kernel : ∀ x ∈ U, ∀ w ∈ U, add x w ∈ K) :
    ∑ x ∈ U, A ^ (Fintype.card E - (off x y z).card) ≤
      ∑ v ∈ K, A ^ (Fintype.card E - (support v).card) := by
  rw [incidences A U (fun x => off x y z), incidences A K support]
  apply sum_le_sum
  intro m _
  by_cases h : (U.filter fun x => m ∈ masks A (off x y z)).Nonempty
  · obtain ⟨w, hw⟩ := h
    obtain ⟨wu, wm⟩ := mem_filter.mp hw
    apply card_le_card_of_injOn (fun x => add x w)
    · intro x hx
      obtain ⟨xu, xm⟩ := mem_filter.mp hx
      refine mem_filter.mpr ⟨kernel x xu w wu, (allowed A _ m).mpr ?_⟩
      intro i hi
      have ne : x i ≠ w i := by
        intro eq
        have eq' := (mem_filter.mp hi).2
        simp [add, eq] at eq'
      have hz : y i = z i := by
        by_contra e
        exact ne (common x xu w wu i (mem_filter.mpr ⟨mem_univ i, e⟩))
      by_cases eq : x i = y i
      · exact (allowed A _ m).mp wm i
          (mem_filter.mpr ⟨mem_univ i, fun e => ne (eq.trans e.symm), hz⟩)
      · exact (allowed A _ m).mp xm i (mem_filter.mpr ⟨mem_univ i, eq, hz⟩)
    · intro x _ v _ eq
      funext i
      have e : xor (x i) (w i) = xor (v i) (w i) := congrFun eq i
      cases h : w i <;> simp [h] at e <;> exact e
  · simp [not_nonempty_iff_eq_empty.mp h]

/-- Full diameter-to-list conversion. C=8 and A=4B in the random graph.
    K may be any set containing all pairwise differences of U. -/
theorem listBound (U K : Finset (Word E)) (y z : Word E) (C : ℕ)
    (diam : ∀ x ∈ U, (diff x y).card ≤ (diff y z).card ∧
      (diff x z).card ≤ (diff y z).card)
    (kernel : ∀ x ∈ U, ∀ w ∈ U, add x w ∈ K)
    (moment : ∑ v ∈ K, A ^ (Fintype.card E - (support v).card) ≤ C * A ^ Fintype.card E) :
    U.card ≤ 2 ^ (diff y z).card * (C * A ^ ((diff y z).card / 2)) := by
  let obs : Word E → (↥(diff y z) → Bool) := fun x i => x i.val
  let d := (diff y z).card
  let n := Fintype.card E
  have ha : 0 < A := Nat.pos_of_ne_zero (NeZero.ne A)
  have hd : d / 2 ≤ n := (Nat.div_le_self _ _).trans (card_le_univ _)
  have block (p : ↥(diff y z) → Bool) :
      (U.filter fun x => obs x = p).card ≤ C * A ^ (d / 2) := by
    let V := U.filter fun x => obs x = p
    have equal : ∀ x ∈ V, ∀ w ∈ V, ∀ i ∈ diff y z, x i = w i := by
      intro x hx w hw i hi
      exact congrFun ((mem_filter.mp hx).2.trans (mem_filter.mp hw).2.symm) ⟨i, hi⟩
    have sub : V ⊆ U := filter_subset _ U
    have kv : ∀ x ∈ V, ∀ w ∈ V, add x w ∈ K :=
      fun x hx w hw => kernel x (sub hx) w (sub hw)
    apply Nat.le_of_mul_le_mul_right _ (show 0 < A ^ (n - d / 2) from Nat.pow_pos ha)
    calc
      V.card * A ^ (n - d / 2) = ∑ _x ∈ V, A ^ (n - d / 2) := by simp
      _ ≤ ∑ x ∈ V, A ^ (n - (off x y z).card) := by
        apply sum_le_sum
        intro x hx
        have ⟨h₁, h₂⟩ := diam x (sub hx)
        exact Nat.pow_le_pow_right ha (Nat.sub_le_sub_left (outside x y z h₁ h₂) n)
      _ ≤ C * A ^ n := (weighted A V K y z equal kv).trans moment
      _ = C * A ^ (d / 2) * A ^ (n - d / 2) := by
        rw [mul_assoc, ← pow_add, Nat.add_sub_of_le hd]
  calc
    U.card = ∑ p, (U.filter fun x => obs x = p).card := by
      simpa using (sum_fiberwise U obs (fun _ => (1 : ℕ))).symm
    _ ≤ ∑ _p : ↥(diff y z) → Bool, C * A ^ (d / 2) := sum_le_sum (fun p _ => block p)
    _ = 2 ^ d * (C * A ^ (d / 2)) := by simp [Fintype.card_fun, d]

#print axioms outside
#print axioms weighted
#print axioms listBound

end ListDiameter
