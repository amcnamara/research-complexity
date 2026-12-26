import Mathlib.Logic.Equiv.Basic
import Mathlib.Logic.Function.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card

namespace SingleGap
open Finset

variable {S J : Type}

def exchanges [DecidableEq S] (F : (S → Bool) → Bool) (a b : S) : Prop :=
  ∀ x : S → Bool, F (x ∘ Equiv.swap a b) = F x

theorem movePair [DecidableEq S] (F : (S → Bool) → Bool)
    (pi : Equiv.Perm S) (fixed : ∀ x, F (x ∘ pi) = F x)
    (a b : S) (same : exchanges F a b) : exchanges F (pi a) (pi b) := by
  intro x
  have conj : (x ∘ Equiv.swap (pi a) (pi b)) ∘ pi =
      (x ∘ pi) ∘ Equiv.swap a b := by
    funext i
    by_cases ha : i = a
    · subst i; simp
    by_cases hb : i = b
    · subst i; simp
    simp only [Function.comp_apply, Equiv.swap_apply_def, pi.injective.eq_iff,
      if_neg ha, if_neg hb]
  rw [← fixed (x ∘ Equiv.swap (pi a) (pi b)), conj, same, fixed]

/-- Any symmetry descends to a permutation of the exchange classes. -/
theorem descend [DecidableEq S] (F : (S → Bool) → Bool)
    (grp : S → J) (onto : Function.Surjective grp)
    (fiber : ∀ a b, grp a = grp b ↔ exchanges F a b)
    (pi : Equiv.Perm S) (fixed : ∀ x, F (x ∘ pi) = F x) :
    ∃ tau : Equiv.Perm J, ∀ a, tau (grp a) = grp (pi a) := by
  classical
  have back : ∀ x, F (x ∘ pi.symm) = F x := by
    intro x
    have h := fixed (x ∘ pi.symm)
    simpa [Function.comp_def] using h.symm
  have h : ∀ a b, grp a = grp b ↔ grp (pi a) = grp (pi b) := by
    intro a b
    rw [fiber, fiber (pi a)]
    exact ⟨movePair F pi fixed a b, fun eq => by
      simpa using movePair F pi.symm back (pi a) (pi b) eq⟩
  choose r hr using onto
  let f := fun i => grp (pi (r i))
  have step : ∀ a, f (grp a) = grp (pi a) :=
    fun a => (h _ _).mp (hr (grp a))
  have inj : Function.Injective f := by
    intro i j eq
    simpa only [hr] using (h (r i) (r j)).mpr eq
  have surj : Function.Surjective f := by
    intro i
    refine ⟨grp (pi.symm (r i)), ?_⟩
    rw [step, Equiv.apply_symm_apply, hr]
  exact ⟨Equiv.ofBijective f ⟨inj,surj⟩, step⟩

/-- Any passing placement, including a spurious decoding, has enough
    fixed edges to cap the number of raised data groups. -/
theorem upper (s : Finset J) (z : J → ℕ) (d a g extra w : ℕ)
    (floor : ∀ i ∈ s, d ≤ z i)
    (mass : w ≤ extra + s.card*d + a)
    (cap : extra + ∑ i ∈ s, z i ≤ w+g) :
    (s.filter (fun i => d < z i)).card ≤ a+g := by
  have h : s.card*d + (s.filter (fun i => d < z i)).card ≤ ∑ i ∈ s, z i := by
    have add : ∀ i ∈ s, d + (if d < z i then 1 else 0) ≤ z i := by
      intro i hi
      have := floor i hi
      split <;> omega
    have hz := sum_le_sum add
    simpa [sum_add_distrib, ← sum_filter] using hz
  omega

#print axioms movePair
#print axioms descend
#print axioms upper
end SingleGap
