import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Common formulas on cells with the same retained bits, allowing
   arbitrary slope substitutions at marked wires. -/
namespace CutRank
open Finset
variable {K C V E Z : Type} [Field K] [AddCommGroup E] [Module K E]
  [AddCommGroup Z] [Module K Z] [AddCommGroup V] [Module K V]

def Reads (D : Set C) (ports : C → Z →ₗ[K] E) (f : C → E) : Prop :=
  ∃ a : E, ∃ b : Z, ∀ x ∈ D, f x = a + ports x b

theorem linear {D : Set C} {ports : C → Z →ₗ[K] E} {f g : C → E}
    (u v : K) (hf : Reads D ports f) (hg : Reads D ports g) :
    Reads D ports (fun x => u • f x + v • g x) := by
  obtain ⟨a,b,h⟩ := hf
  obtain ⟨p,q,t⟩ := hg
  refine ⟨u • a + v • p, u • b + v • q, ?_⟩
  intro x hx
  dsimp only
  rw [h x hx,t x hx,smul_add,smul_add,map_add,map_smul,map_smul]
  abel

/-- Connectivity is required on the entire region, not on a bit class.
    A dependent gate only uses a common jump description on that region. -/
theorem decode (D : Set C) (ports : C → Z →ₗ[K] E) (f : ℕ → C → E)
    (adj : C → C → Prop)
    (connected : ∀ p : C → E, (∀ x y, adj x y → p x = p y) → ∃ a, ∀ x, p x = a)
    (step : ∀ i, (∀ j < i, Reads D ports (f j)) →
      Reads D ports (f i) ∨ ∃ g, Reads D ports g ∧
        ∀ x y, adj x y → f i x - f i y = g x - g y)
    (i : ℕ) : Reads D ports (f i) := by
  induction i using Nat.strong_induction_on with
  | h i ih =>
    rcases step i ih with h | ⟨g,h,e⟩
    · exact h
    obtain ⟨a,b,hg⟩ := h
    obtain ⟨c,hc⟩ := connected (fun x => f i x - g x)
      (fun x y hxy => by
        dsimp only
        calc
          _ = (f i x - f i y) + (f i y - g x) := by abel
          _ = _ := by rw [e x y hxy]; abel)
    refine ⟨c+a,b,?_⟩
    intro x hx
    rw [add_assoc,← hg x hx,← hc x,sub_add_cancel]

section Rank
variable [FiniteDimensional K V] [FiniteDimensional K Z]

def core (p : V →ₗ[K] E) (r : V →ₗ[K] Z) :=
  LinearMap.range (p.comp (LinearMap.ker r).subtype)

/-- The same space works throughout a bit class. -/
theorem survives (p : V →ₗ[K] E) (r : V →ₗ[K] Z) (z : Z →ₗ[K] E)
    (W : Submodule K E)
    (hi : Function.Injective (fun v => p v + z (r v)))
    (hw : ∀ v, p v + z (r v) ∈ W) :
    core p r ≤ W ∧
    Module.finrank K V ≤ Module.finrank K Z + Module.finrank K (core p r) := by
  have cancel (x : LinearMap.ker r) : p x.val + z (r x.val) = p x.val := by
    rw [show r x.val = 0 from x.property, map_zero,add_zero]
  constructor
  · rintro _ ⟨x,rfl⟩
    change p x.val ∈ W
    rw [← cancel x]
    exact hw _
  · have inj : Function.Injective (p.comp (LinearMap.ker r).subtype) := by
      intro x y h
      apply Subtype.ext
      apply hi
      dsimp only
      rw [cancel x,cancel y]
      exact h
    unfold core
    rw [LinearMap.finrank_range_of_inj inj]
    have dim := r.finrank_range_add_finrank_ker
    have le := Submodule.finrank_le (LinearMap.range r)
    omega

/-- A center can have many favorable chambers. No disjointness of
    the possible encodings is required. -/
theorem packets {I : Type} [Fintype I] (T : Finset C) (W : C → Submodule K E)
    (p : I → V →ₗ[K] E) (r : I → V →ₗ[K] Z) (M : ℕ)
    (rare : ∀ U : Submodule K E, Module.finrank K V ≤
      Module.finrank K Z + Module.finrank K U →
      ∀ S : Finset C, S ⊆ T → (∀ x ∈ S, U ≤ W x) → S.card ≤ M)
    (supply : ∀ x ∈ T, ∃ i, ∃ z : Z →ₗ[K] E,
      Function.Injective (fun v => p i v + z (r i v)) ∧
      ∀ v, p i v + z (r i v) ∈ W x) :
    T.card ≤ Fintype.card I * M := by
  classical
  let good (i : I) := T.filter fun x => core (p i) (r i) ≤ W x ∧
    Module.finrank K V ≤ Module.finrank K Z + Module.finrank K (core (p i) (r i))
  have incl : T ⊆ univ.biUnion good := by
    intro x h
    obtain ⟨i,z,a,b⟩ := supply x h
    exact mem_biUnion.mpr ⟨i,mem_univ i,mem_filter.mpr ⟨h,survives _ _ _ _ a b⟩⟩
  have few (i : I) : (good i).card ≤ M := by
    rcases (good i).eq_empty_or_nonempty with e|⟨x,h⟩
    · simp [e]
    exact rare _ (mem_filter.mp h).2.2 _ (filter_subset _ _)
      (fun _ a => (mem_filter.mp a).2.1)
  exact (card_le_card incl).trans (card_biUnion_le.trans (by
    simpa using (sum_le_sum (s := univ) (fun i _ => few i))))
end Rank

theorem loss (m q : ℕ) (hp : 1 ≤ q) :
    q * (q-1) * m^2 + q*m^2 = (q*m)^2 := by
  obtain ⟨a, rfl⟩ := Nat.exists_eq_add_of_le hp
  rw [show 1 + a - 1 = a by omega]
  ring

#print axioms linear
#print axioms decode
#print axioms survives
#print axioms packets
#print axioms loss
end CutRank
