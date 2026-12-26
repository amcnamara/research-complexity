import Mathlib.Data.Fintype.Card

namespace WidthCheck
open Finset

variable {V C W : Type} [DecidableEq V] [DecidableEq C] [Fintype C]

/-- A partial record fixes at most one value for each wire. -/
def Agree (r s : W → Option Bool) : Prop :=
  ∀ w b d, r w = some b → s w = some d → b = d

/-- Slots include the anchor and any joined singleton padding.
    Non-live vertices are isolated. The edge to the anchor is
    the only place where the availability of a record is tested. -/
def Adj (slot : V → C) (anchor : C) (live allowed : V → Prop)
    (row : V → W → Option Bool) (u v : V) : Prop :=
  live u ∧ live v ∧ slot u ≠ slot v ∧
  (slot u = anchor → allowed v) ∧ (slot v = anchor → allowed u) ∧
  Agree (row u) (row v)

/-- Even with isolates and the extra slots, a clique of the prescribed
    size exists exactly when one common valuation satisfies each slot. -/
theorem records (slot : V → C) (anchor : C) (other : ∃ c, c ≠ anchor)
    (live allowed : V → Prop) (free : ∀ v, slot v = anchor → allowed v)
    (row : V → W → Option Bool) :
    (∃ S : Finset V, Fintype.card C ≤ S.card ∧
        ∀ u ∈ S, ∀ v ∈ S, u ≠ v → Adj slot anchor live allowed row u v) ↔
    (∃ σ : W → Bool, ∀ c : C, ∃ v, slot v = c ∧ live v ∧ allowed v ∧
        ∀ w b, row v w = some b → σ w = b) := by
  classical
  constructor
  · rintro ⟨S, big, pair⟩
    have inj : Set.InjOn slot (↑S : Set V) := by
      intro u hu v hv same
      by_contra ne
      exact (pair u hu v hv ne).2.2.1 same
    have all : S.image slot = univ := by
      apply eq_of_subset_of_card_le (subset_univ _)
      rw [card_image_iff.mpr inj, card_univ]
      exact big
    have pick (c : C) : ∃ v ∈ S, slot v = c := by
      apply mem_image.mp
      rw [all]
      exact mem_univ c
    choose f mem col using pick
    have link (i j : C) (diff : i ≠ j) :
        Adj slot anchor live allowed row (f i) (f j) := by
      apply pair _ (mem i) _ (mem j)
      intro e
      exact diff ((col i).symm.trans ((congrArg slot e).trans (col j)))
    have fit (i j : C) : Agree (row (f i)) (row (f j)) := by
      by_cases eq : i = j
      · subst j
        intro w b d hb hd
        exact Option.some.inj (hb.symm.trans hd)
      · exact (link i j eq).2.2.2.2.2
    let σ (w : W) := decide (∃ i, row (f i) w = some true)
    refine ⟨σ, fun c => ⟨f c, col c, ?_, ?_, ?_⟩⟩
    · by_cases eq : c = anchor
      · obtain ⟨d, hd⟩ := other
        exact (link c d (by rw [eq]; exact Ne.symm hd)).1
      · exact (link c anchor eq).1
    · by_cases eq : c = anchor
      · exact free _ ((col c).trans eq)
      · exact (link anchor c (Ne.symm eq)).2.2.2.1 (col anchor)
    · intro w b h
      cases b with
      | true => exact decide_eq_true (show ∃ i, row (f i) w = some true from ⟨c, h⟩)
      | false =>
        have none : ¬∃ i, row (f i) w = some true := by
          rintro ⟨i, hi⟩
          exact Bool.false_ne_true (fit c i w false true h hi)
        exact decide_eq_false none
  · rintro ⟨σ, ok⟩
    choose f col hl ha hv using ok
    have inj : Function.Injective f := Function.LeftInverse.injective (g := slot) col
    refine ⟨univ.image f, ?_, ?_⟩
    · rw [card_image_of_injective _ inj, card_univ]
    · intro u hu v hv' diff
      obtain ⟨i, _, rfl⟩ := mem_image.mp hu
      obtain ⟨j, _, rfl⟩ := mem_image.mp hv'
      refine ⟨hl i, hl j, ?_, fun _ => ha j, fun _ => ha i, ?_⟩
      · rw [col, col]
        exact fun e => diff (congrArg f e)
      · intro w b d hb hd
        exact (hv i w b hb).symm.trans (hv j w d hd)

/-- Write the width as d+1. Any weight of the two pinned branches
    shifts a full central band to a legal strip. -/
theorem central (n Q b c a d D : ℕ) (small : 16*Q ≤ n) (branch : b ≤ Q)
    (sum : D + Q + 2*b = n) (pin : c ≤ 2*b)
    (lo : n ≤ 3*a) (hi : 3*(a+d) ≤ 2*n) :
    Q ≤ a-c ∧ a-c+d ≤ D ∧
    ∀ k t : ℕ, (a ≤ c+k+t ∧ c+k+t ≤ a+d) ↔
      (a-c ≤ k+t ∧ k+t ≤ a-c+d) := by
  refine ⟨by omega, by omega, ?_⟩
  intro k t
  omega

/-- B is half the order rounded up. U counts the core vertices and
    p its nonempty parts including the anchor. -/
theorem padding (v U p : ℕ) (parts : 2 ≤ p) (core : p ≤ U)
    (small : 4*U ≤ v) :
    let B := (v+1)/2
    2 ≤ B ∧ p+(B-p) = B ∧ U+(B-p) ≤ v := by
  dsimp
  omega

/-- At the cut each branch has u subtrees of s seeds and u-1
    single seeds above the cut. Charge both branches and the graph.
    The premise for the next height is the failed capacity test. -/
theorem budget (m u v W s Q : ℕ) (hm : 0 < m) (hu : 0 < u)
    (next : v < 4*W*(2*s+1)) (total : m*(u*(s+1)) ≤ Q) :
    (2*(u+(u-1))+1)*m*v < 32*W*Q := by
  have cap : v < 8*W*(s+1) := by
    rw [Nat.mul_add, ← Nat.mul_assoc, Nat.mul_one, Nat.mul_right_comm 4 W 2] at next
    change v < 8*W*s + 4*W at next
    rw [Nat.mul_add, Nat.mul_one]
    omega
  have h : m*u*v < 8*W*Q := by
    calc
      _ < m*u*(8*W*(s+1)) := Nat.mul_lt_mul_of_pos_left cap (Nat.mul_pos hm hu)
      _ = 8*W*(m*(u*(s+1))) := by ac_rfl
      _ ≤ 8*W*Q := Nat.mul_le_mul_left _ total
  calc
    _ ≤ 4*u*m*v := Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by omega))
    _ = 4*(m*u*v) := by ac_rfl
    _ < 4*(8*W*Q) := by omega
    _ = 32*W*Q := by simp only [← Nat.mul_assoc]

#print axioms records
#print axioms central
#print axioms padding
#print axioms budget
end WidthCheck
