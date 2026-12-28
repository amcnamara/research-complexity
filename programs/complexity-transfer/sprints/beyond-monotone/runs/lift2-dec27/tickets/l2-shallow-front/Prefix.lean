import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Fintype.Card

/- Finite parts of the shallow prefix projection.
   The type α represents the allowed positive choices in one block.
   The maximum and the decreasing rank are assumptions at this interface. -/

namespace ShallowFront
open Finset Polynomial

theorem permission {K : Type*} [Field K] (off : Finset K) (d : ℕ) :
    (∃ p : K[X], p.Monic ∧ p.natDegree = d ∧ ∀ i ∈ off, p.eval i = 0) ↔
      off.card ≤ d := by
  constructor
  · rintro ⟨p, hp, rfl, hz⟩
    apply card_le_degree_of_subset_roots
    intro i hi
    exact (mem_roots hp.ne_zero).2 (hz i hi)
  · intro h
    let f : K[X] := ∏ i ∈ off, (X - C i)
    have mf : f.Monic := monic_prod_X_sub_C (fun x : K => x) off
    have mx : (X ^ (d - off.card) : K[X]).Monic := monic_X_pow _
    refine ⟨f * X ^ (d - off.card), mf.mul mx, ?_, ?_⟩
    · rw [natDegree_mul mf.ne_zero mx.ne_zero, natDegree_X_pow]
      have hf : f.natDegree = off.card :=
        natDegree_finset_prod_X_sub_C_eq_card off (fun x : K => x)
      omega
    · intro i hi
      have hroot : i ∈ f.roots := by
        unfold f
        rw [roots_prod_X_sub_C]
        exact hi
      have hz : f.eval i = 0 := (mem_roots mf.ne_zero).1 hroot
      rw [eval_mul, hz, zero_mul]

/-- After several stages, tying every remaining star to one bit gives it back. -/
theorem tie (ones zeros stars : ℕ) (h₁ : ones < zeros + stars)
    (h₀ : zeros < ones + stars) (x : Bool) :
    decide (zeros + (if x then 0 else stars) < ones + (if x then stars else 0)) = x := by
  cases x <;> simp <;> omega

variable {ι α : Type*} [DecidableEq ι]

def agrees (s : Finset ι) (x y : ι → α) : Prop := ∀ i ∈ s, x i = y i

def same (j : ℕ) (u v : ℕ → Bool) : Prop := ∀ l < j, u l = v l

/-- One polarity of the frozen test has short certificates. -/
def cert (w : ℕ) (g : (ι → α) → Bool) : Prop :=
  ∃ b, ∀ x, g x = b → ∃ s : Finset ι, s.card ≤ w ∧
    ∀ y, agrees s y x → g y = b

variable (p : (ι → α) → ℕ → Bool) (w : ℕ)

/-- On each prefix domain the next bit agrees with a test having cert.
    No behavior is required of this test off that domain. -/
def guards (j : ℕ) : Prop :=
  ∀ l < j, ∀ a, ∃ g, cert w g ∧ ∀ x, same l (p x) a → p x l = g x

theorem freeze (d : α) (j : ℕ) (hg : guards p w j) :
    ∃ (s : Finset ι) (x : ι → α), s.card ≤ j * w ∧
      ∀ y, agrees s y x → same j (p y) (p x) := by
  induction j with
  | zero => exact ⟨∅, fun _ => d, by simp, fun _ _ _ hl => by omega⟩
  | succ j ih =>
    obtain ⟨s, x, hs, fix⟩ := ih (fun l hl => hg l (by omega))
    obtain ⟨g, ⟨b, short⟩, eq⟩ := hg j (by omega) (p x)
    by_cases yes : ∃ y, agrees s y x ∧ g y = b
    · obtain ⟨y, hy, gy⟩ := yes
      obtain ⟨u, hu, force⟩ := short y gy
      refine ⟨s ∪ u, y, ?_, ?_⟩
      · rw [Nat.succ_mul]
        exact (card_union_le _ _).trans (Nat.add_le_add hs hu)
      intro z hz l hl
      have az : agrees s z x :=
        fun i hi => (hz i (mem_union_left _ hi)).trans (hy i hi)
      have ay := fix y hy
      have bz := fix z az
      by_cases last : l = j
      · subst l
        rw [eq z bz, eq y ay, gy]
        exact force z (fun i hi => hz i (mem_union_right _ hi))
      exact (bz l (by omega)).trans (ay l (by omega)).symm
    · refine ⟨s, x, ?_, ?_⟩
      · rw [Nat.succ_mul]; omega
      intro z hz l hl
      have hx : agrees s x x := fun _ _ => rfl
      by_cases last : l = j
      · subst l
        rw [eq z (fix z hz), eq x (fix x hx)]
        have gx : g x ≠ b := fun h => yes ⟨x, hx, h⟩
        have gz : g z ≠ b := fun h => yes ⟨z, hz, h⟩
        cases b <;> cases ax : g x <;> cases az : g z <;> simp_all
      exact fix z hz l (by omega)

/-- The strict descent assumption follows in the hand proof by extracting
    a monotone circuit if the next block would leave the rank unchanged. -/
theorem descent (d : α) (rank : (ι → α) → ℕ)
    (drop : ∀ x i, x i = d → ∃ v, rank (Function.update x i v) < rank x)
    (s u : Finset ι) (sep : Disjoint s u) (x : ι → α) (fresh : ∀ i ∈ u, x i = d) :
    ∃ y, agrees s y x ∧ rank y + u.card ≤ rank x := by
  induction u using Finset.induction_on generalizing x with
  | empty => exact ⟨x, fun _ _ => rfl, by simp⟩
  | @insert i u hi ih =>
    obtain ⟨v, hv⟩ := drop x i (fresh i (mem_insert_self ..))
    have si : i ∉ s := fun h => disjoint_left.mp sep h (mem_insert_self ..)
    have su : Disjoint s u := disjoint_left.mpr fun _ h h' =>
      disjoint_left.mp sep h (mem_insert_of_mem h')
    have fr : ∀ a ∈ u, Function.update x i v a = d := by
      intro a ha
      have ne : a ≠ i := by rintro rfl; exact hi ha
      rw [Function.update_of_ne ne, fresh a (mem_insert_of_mem ha)]
    obtain ⟨y, hy, dec⟩ := ih su _ fr
    refine ⟨y, ?_, ?_⟩
    · intro a ha
      have ne : a ≠ i := by rintro rfl; exact si ha
      rw [hy a ha, Function.update_of_ne ne]
    rw [card_insert_of_not_mem hi]
    omega

/-- Rank is the integer transcript. Equal prefixes imply a difference
    strictly below the number Q of available suffix strings. -/
theorem prefixBudget [Fintype ι] (d : α) (j Q : ℕ) (hg : guards p w j)
    (rank : (ι → α) → ℕ)
    (drop : ∀ x i, x i = d → ∃ v, rank (Function.update x i v) < rank x)
    (cap : ∀ x y, same j (p x) (p y) → rank x < rank y + Q) :
    Fintype.card ι + 1 ≤ j * w + Q := by
  obtain ⟨s, a, hs, fixed⟩ := freeze p w d j hg
  let x : ι → α := fun i => if i ∈ s then a i else d
  have xa : agrees s x a := fun i hi => if_pos hi
  have sep : Disjoint s (univ \ s) :=
    disjoint_left.mpr fun _ hi h => (mem_sdiff.mp h).2 hi
  obtain ⟨y, hy, dec⟩ := descent d rank drop s (univ \ s) sep x
    (fun _ hi => if_neg (mem_sdiff.mp hi).2)
  have ya : agrees s y a := fun i hi => (hy i hi).trans (xa i hi)
  have bd := cap x y (fun l hl => (fixed x xa l hl).trans (fixed y ya l hl).symm)
  rw [card_sdiff (subset_univ _), card_univ] at dec
  omega

#print axioms permission
#print axioms tie
#print axioms freeze
#print axioms descent
#print axioms prefixBudget

end ShallowFront
