import Std.Tactic

/- Logical and numerical parts of the reduction in bases.md.
   The spaces and finite samples realizing the hypotheses are hand arguments. -/
namespace BasisWindows

def guard (a g R p nullity : Nat) : Prop :=
  p = a ∨ R ≤ p + g ∨ a ≤ nullity + p

theorem rightBranch (a g R r q w : Nat) (hr : r ≤ R)
    (charge : r + q = w) (low : a ≤ w) :
    min r a ≤ min R a ∧ guard a g R (min r a) q := by
  unfold guard
  omega

theorem surplus (a g R r q p w : Nat) (hr : r ≤ R)
    (charge : r + q = w) (high : w ≤ a + g)
    (passes : guard a g R p q) : r ≤ p + g := by
  unfold guard at passes
  omega

/-- This version uses addition, so it includes a nonpositive dual threshold. -/
theorem dualGuard (n b a g p R q c : Nat)
    (positions : a + g + b = n) (lost : R + q + c = n)
    (active : p + g < R) :
    (a ≤ q + p ↔ ¬(n + p + 1 ≤ c + R + a)) ∧
    n + p + 1 ≤ b + R + a := by omega

/-- One list is tested on the original forms and all modifiers.
    The formal witnesses for dependence range over nonzero coefficient lists. -/
def passes {X Z W : Type} (S : X → Prop) (tau : X)
    (eval : Z → X → Bool) (modif : W → X → Bool) : Prop :=
  (∀ z, ∃ x, S x ∧ eval z x = true) ∧
  (∀ w z, ∃ x, S x ∧ (eval z x ^^ (eval z tau && modif w x)) = true)

theorem preserves {X Z W : Type} {S : X → Prop} {tau : X}
    {eval : Z → X → Bool} {modif : W → X → Bool}
    (yes : S tau) (independent : ∀ z, ∃ x, S x ∧ eval z x = true)
    (zero : ∀ w, modif w tau = false) :
    passes S tau eval modif := by
  refine ⟨independent, ?_⟩
  intro w z
  cases h : eval z tau with
  | true => exact ⟨tau, yes, by simp [h, zero w]⟩
  | false =>
    obtain ⟨x, hx, v⟩ := independent z
    exact ⟨x, hx, by simp [h, v]⟩

theorem detects {X Z W : Type} {S : X → Prop} {tau : X}
    {eval : Z → X → Bool} {modif : W → X → Bool} (w : W) (z : Z)
    (one : eval z tau = true)
    (same : ∀ x, S x → eval z x = modif w x) :
    ¬passes S tau eval modif := by
  intro all
  obtain ⟨x, hx, hit⟩ := all.2 w z
  have hv := same x hx
  rw [one, hv] at hit
  cases e : modif w x <;> simp [e] at hit

/-- Once a fixed trial table is chosen, incidence counts on all bases and
    the forced errors of selected tests on all deficient sets suffice. -/
theorem separate {X J : Type} (le : X → X → Prop) (yes no : X → Prop)
    (trials : Nat) (positive : 0 < trials) (score : J → X → Nat)
    (mono : ∀ j x y, le x y → score j x ≤ score j y)
    (bases : ∀ x, yes x → ∃ z, le z x ∧ ∀ j, 35 * trials ≤ 128 * score j z)
    (tops : ∀ y, no y → ∃ t, le y t ∧ ∃ j, 128 * score j t ≤ 33 * trials) :
    (∀ x, yes x → ∀ j, 17 * trials ≤ 64 * score j x) ∧
    (∀ y, no y → ¬∀ j, 17 * trials ≤ 64 * score j y) := by
  constructor
  · intro x hx j
    obtain ⟨z, hzx, all⟩ := bases x hx
    have bound := all j
    have inc := mono j z x hzx
    omega
  · intro y hy all
    obtain ⟨t, hyt, j, limit⟩ := tops y hy
    have bound := all j
    have inc := mono j y t hyt
    omega

theorem offsets (total h size rank extra afterSize afterRank : Nat)
    (ok : rank ≤ h) (balance : afterSize + h = total + size)
    (pivot : afterRank + h = total + rank) :
    (size = h → rank = h → afterSize = total ∧ afterRank = total) ∧
    (size = h + extra → rank + 1 = h →
      afterSize = total + extra ∧ afterRank + 1 = total) ∧
    total - afterRank = h - rank := by omega

#print axioms rightBranch
#print axioms surplus
#print axioms dualGuard
#print axioms preserves
#print axioms detects
#print axioms separate
#print axioms offsets

end BasisWindows
