import ObservationSupport
import Mathlib.Logic.Equiv.Basic

/-!
Fix the projection and vary the action. When does the cap on the number of
ones preserve agreement within fibers for every projection-preserving action?
-/
namespace FiberSize

open Finset VisibleLabels ObservationSupport
open scoped Classical

variable {X A B : Type}

/-- Permutations preserving a fixed value at every point. -/
private def within (v : X → B) : Renamings X where
  allowed f := Function.Bijective f ∧ ∀ z, v (f z) = v z
  identity := ⟨Function.bijective_id, fun _ => rfl⟩
  inverse := by
    intro f hf
    let e := Equiv.ofBijective f hf.1
    refine ⟨e.symm, ⟨e.symm.bijective, ?_⟩, fun z => e.symm_apply_apply z⟩
    intro z
    have h := hf.2 (e.symm z)
    rw [show f (e.symm z) = z from e.apply_symm_apply z] at h
    exact h.symm
  compose := by
    intro f g hf hg
    exact ⟨hg.1.comp hf.1, fun z => (hg.2 (f z)).trans (hf.2 z)⟩

private theorem within_iff (v : X → B) (x y : X) :
    (orbit (within v)).r x y ↔ v x = v y := by
  constructor
  · rintro ⟨f, hf, rfl⟩
    exact (hf.2 x).symm
  · intro he
    refine ⟨Equiv.swap x y, ⟨(Equiv.swap x y).bijective, ?_⟩, Equiv.swap_apply_left x y⟩
    intro z
    by_cases hx : z = x
    · subst z
      rw [Equiv.swap_apply_left, he]
    by_cases hy : z = y
    · subst z
      rw [Equiv.swap_apply_right, he]
    rw [Equiv.swap_apply_of_ne_of_ne hx hy]

variable [Fintype X] (p : X → A)

noncomputable def fiber (a : A) : Finset X :=
  univ.filter fun z => p z = a

private theorem mem_fiber {a : A} {x : X} : x ∈ fiber p a ↔ p x = a := by
  simp only [fiber, mem_filter, mem_univ, true_and]

private theorem mem_orbit (G : Renamings X) {x y : X} :
    y ∈ orbitPoints G x ↔ (orbit G).r x y := by
  simp only [orbitPoints, mem_filter, mem_univ, true_and]

/-- Distinct orbits in one fiber have disjoint point sets in that fiber. -/
theorem two_orbits (G : Renamings X)
    (pres : ∀ g, G.allowed g → ∀ z, p (g z) = p z)
    {x y : X} (hp : p x = p y) (hne : ¬ (orbit G).r x y) :
    (orbitPoints G x).card + (orbitPoints G y).card ≤ (fiber p (p x)).card := by
  have disj : Disjoint (orbitPoints G x) (orbitPoints G y) := by
    apply disjoint_left.mpr
    intro z hx hy
    exact hne ((orbit G).iseqv.trans ((mem_orbit G).mp hx)
      ((orbit G).iseqv.symm ((mem_orbit G).mp hy)))
  rw [← card_union_of_disjoint disj]
  apply card_le_card
  intro z hz
  apply (mem_fiber p).mpr
  rcases mem_union.mp hz with h | h
  · obtain ⟨g, hg, rfl⟩ := (mem_orbit G).mp h
    exact pres g hg x
  · obtain ⟨g, hg, rfl⟩ := (mem_orbit G).mp h
    exact (pres g hg y).trans hp.symm

/-- For a small enough fiber the capped observations test every pair in it. -/
theorem pair_iff (G : Renamings X) (k : ℕ)
    (pres : ∀ g, G.allowed g → ∀ z, p (g z) = p z)
    {x y : X} (hp : p x = p y) (size : (fiber p (p x)).card ≤ 2 * k + 1) :
    (∀ q, Allowed G k q → q x = q y) ↔ AgreeInvariant G x y := by
  constructor
  · intro h
    apply (VisibleLabels.invariant_iff G x y).mpr
    by_contra hne
    have total := (two_orbits p G pres hp hne).trans size
    have small : min (orbitPoints G x).card (orbitPoints G y).card ≤ k := by omega
    obtain ⟨q, hq, diff⟩ := (separation_iff G k x y).mpr ⟨hne, small⟩
    exact diff (h q hq)
  · exact fun h q hq => h Bool q hq.1

/-- If a fiber is too large, one action hides a split there from every
    capped observation, while leaving each other nonempty fiber transitive. -/
theorem hidden_split (a : A) (k : ℕ) (large : 2 * k + 1 < (fiber p a).card) :
    ∃ G : Renamings X,
      (∀ g, G.allowed g → ∀ z, p (g z) = p z) ∧
      (∀ x y, p x = p y → ∀ q, Allowed G k q → q x = q y) ∧
      ¬ (∀ x y, p x = p y → AgreeInvariant G x y) := by
  obtain ⟨s, sub, card⟩ := exists_subset_card_eq
    (show k + 1 ≤ (fiber p a).card by omega)
  let t := fiber p a \ s
  have bigT : k < t.card := by
    dsimp [t]
    rw [card_sdiff sub]
    omega
  let v := fun z => (p z, z ∈ s)
  let G := within v
  have pres : ∀ g, G.allowed g → ∀ z, p (g z) = p z :=
    fun g hg z => congrArg Prod.fst (hg.2 z)
  have big (x : X) (hx : p x = a) : k < (orbitPoints G x).card := by
    by_cases hxs : x ∈ s
    · refine lt_of_lt_of_le (show k < s.card by omega) (card_le_card ?_)
      intro y hy
      apply (mem_orbit G).mpr
      apply (within_iff v x y).mpr
      exact Prod.ext (hx.trans ((mem_fiber p).mp (sub hy)).symm)
        (propext (iff_of_true hxs hy))
    · refine lt_of_lt_of_le bigT (card_le_card ?_)
      intro y hy
      obtain ⟨hyf, hys⟩ := mem_sdiff.mp hy
      apply (mem_orbit G).mpr
      apply (within_iff v x y).mpr
      exact Prod.ext (hx.trans ((mem_fiber p).mp hyf).symm)
        (propext (iff_of_false hxs hys))
  refine ⟨G, pres, ?_, ?_⟩
  · apply (ObservationSupport.fibers_iff G k p pres).mpr
    intro x small y
    have outside : p x ≠ a := fun h => Nat.not_le_of_lt (big x h) small
    rw [within_iff v]
    refine ⟨fun hp => Prod.ext hp ?_, fun hv => congrArg Prod.fst hv⟩
    have hxs : x ∉ s := fun h => outside ((mem_fiber p).mp (sub h))
    have hys : y ∉ s := fun h => outside (hp.trans ((mem_fiber p).mp (sub h)))
    exact propext (iff_of_false hxs hys)
  · intro full
    obtain ⟨x, hx⟩ := card_pos.mp (show 0 < s.card by omega)
    obtain ⟨y, hy⟩ := card_pos.mp (show 0 < t.card by omega)
    have hp := ((mem_fiber p).mp (sub hx)).trans ((mem_fiber p).mp (mem_sdiff.mp hy).1).symm
    have same := (VisibleLabels.invariant_iff G x y).mp (full x y hp)
    have eq : (x ∈ s) = (y ∈ s) := congrArg Prod.snd ((within_iff v x y).mp same)
    exact (mem_sdiff.mp hy).2 (eq.mp hx)

/-- The projection is fixed. The quantifier over actions is essential. -/
theorem uniform_iff (k : ℕ) :
    (∀ G : Renamings X, (∀ g, G.allowed g → ∀ z, p (g z) = p z) →
      ((∀ x y, p x = p y → ∀ q, Allowed G k q → q x = q y) ↔
       (∀ x y, p x = p y → AgreeInvariant G x y))) ↔
    ∀ a, (fiber p a).card ≤ 2 * k + 1 := by
  constructor
  · intro h a
    by_contra! large
    obtain ⟨G, pres, capped, noFull⟩ := hidden_split p a k large
    exact noFull ((h G pres).mp capped)
  · intro bound G pres
    exact ⟨fun h x y hp => (pair_iff p G k pres hp (bound (p x))).mp (h x y hp),
      fun h x y hp q hq => h x y hp Bool q hq.1⟩

#print axioms pair_iff
#print axioms hidden_split
#print axioms uniform_iff

end FiberSize
