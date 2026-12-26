import CslibFrontier.Computability.Circuit.Boolean.PackedNegations
import CslibFrontier.Computability.Circuit.MapOp
import CslibFrontier.Computability.Circuit.Boolean.Substitution

/-!
The dual of an AND packing in CF's actual Boolean DAG model.
Compare the private zero-NOT duality in CF Boolean/SparseWindow.lean, lines 584–631.
Here a homomorphism of interpretations transports an arbitrary randomized family.
-/

namespace Cslib.Circuits.Boolean.Host
open Signed Convexity

variable {n l b s q : ℕ}

def complement (x : BitString n) : BitString n := Bool.not ∘ x

@[simp] theorem twice (x : BitString n) : complement (complement x) = x := by
  funext i
  simp [complement]

def dual (f : BooleanFunction n) : BooleanFunction n := fun x => !(f (complement x))

@[simp] theorem involutive (f : BooleanFunction n) : dual (dual f) = f := by
  funext x
  simp [dual]

private def swapOp : signature.Hom signature where
  toFun
    | .const v => .const (!v)
    | .or => .and
    | .and => .or
    | .not => .not
  arity_eq g := by cases g <;> rfl

private def alternate : Interpretation signature Bool :=
  fun g v => !(interpretation g (Bool.not ∘ v))

private instance : swapOp.Preserves alternate interpretation where
  interpret_eq g v := by
    cases g with
    | const => rfl
    | not => change (!v 0) = !(!(!v 0)); simp
    | and =>
      change (v 0 || v 1) = !((!v 0) && (!v 1))
      simp
    | or =>
      change (v 0 && v 1) = !((!v 0) || (!v 1))
      simp

private def negate : Homomorphism interpretation alternate where
  map := Bool.not
  homomorphic g x := by
    have e : Bool.not ∘ (Bool.not ∘ x) = x := by funext i; simp
    simp only [alternate, e]

private theorem swap_eval (C : Circuit signature n 1) (x : BitString n) :
    (C.mapOp swapOp).eval interpretation x 0 =
      !(C.eval interpretation (complement x) 0) := by
  rw [Circuit.eval_mapOp (I := alternate)]
  have h := congrFun (C.map_eval negate (complement x)) 0
  change (!(C.eval interpretation (complement x) 0)) =
    C.eval alternate (complement (complement x)) 0 at h
  simpa using h.symm

private theorem swap_cost (C : Circuit signature n 1) :
    (C.mapOp swapOp).program.cost notCost = C.program.cost notCost := by
  have eq : notCost ∘ swapOp = notCost := by funext g; cases g <;> rfl
  change (C.program.mapOp swapOp).cost notCost = _
  rw [Program.cost_mapOp, eq]

theorem dual_test_iff {g : BooleanFunction l} : IsTest s (dual g) ↔ IsTest s g := by
  have step (f : BooleanFunction l) : IsTest s f → IsTest s (dual f) := by
    rintro ⟨C, h, z, corr⟩
    exact ⟨C.mapOp swapOp, h, (swap_cost C).trans z, fun x => by rw [swap_eval, corr]; rfl⟩
  exact ⟨fun h => by simpa using step _ h, step g⟩

/-- Constants and repeated wires are permitted. Blocks vary independently. -/
def PacksAnd (F : BooleanFunction n) (b : ℕ) (g : BooleanFunction l) : Prop :=
  ∃ ρ : Fin n → (Fin b × Fin l) ⊕ Bool, ∀ x : Fin b → BitString l,
    F (fun i => (ρ i).elim (fun j => x j.1 j.2) id) = true ↔ ∀ j, g (x j) = true

theorem dual_pack {F : BooleanFunction n} {g : BooleanFunction l}
    (h : PacksAnd F b g) : Packs (dual F) b (dual g) := by
  obtain ⟨ρ, spec⟩ := h
  refine ⟨fun i => (ρ i).map id Bool.not, fun x => ?_⟩
  have eq : complement (fun i => ((ρ i).map id Bool.not).elim (fun j => x j.1 j.2) id) =
      fun i => (ρ i).elim (fun j => complement (x j.1) j.2) id := by
    funext i
    simp only [complement, Function.comp_apply]
    cases ρ i <;> simp
  simpa [dual, eq] using not_congr (spec fun j => complement (x j))

/-- AND transfer with the original vote budget and the same pointwise probability. -/
theorem bound_of_and {F : BooleanFunction n} {g : BooleanFunction l}
    (blocks : PacksAnd F b g) (one : g (fun _ => true) = true)
    (hard : ¬ IsTest (voteCost n s q) g)
    {ι : Type*} [Fintype ι] (p : StdSimplex ℝ ι) (C : ι → Circuit signature n 1)
    (size : ∀ i, (C i).size ≤ s) (neg : ∀ i, (C i).program.cost notCost ≤ q)
    (good : ∀ x, (2 : ℝ) / 3 ≤ ∑ j, p.weights j *
      ((decide ((C j).eval interpretation x 0 = F x)).toNat : ℝ)) :
    b ≤ 6 * (2^q - 1) := by
  have zero : dual g 0 = false := by
    change (!(g (fun _ => true))) = false
    rw [one]; rfl
  apply not_bound_of_packed (dual_pack blocks) zero (mt dual_test_iff.mp hard)
      p (fun i => (C i).mapOp swapOp) size
  · exact fun i => (swap_cost _).trans_le (neg i)
  · intro x
    simpa [swap_eval, dual] using good (complement x)

open Cslib.BitString

/-- A promise on the target is enough if one fixed projection lands inside the
band on the entire block cube. We charge both constant gates. -/
theorem bound_in_band {F : BooleanFunction n} {g : BooleanFunction l} {lo D : ℕ}
    (ρ : Fin n → Fin (b * l) ⊕ Bool)
    (inside : ∀ x, lo ≤ weight (substitute ρ x) ∧ weight (substitute ρ x) < lo + D)
    (blocks : ∀ x, F (substitute ρ x) = true ↔
      ∀ j : Fin b, g (fun k => x (finProdFinEquiv (j, k))) = true)
    (one : g (fun _ => true) = true)
    (hard : ¬ IsTest (voteCost (b * l) (s + 2) q) g)
    {ι : Type*} [Fintype ι] (p : StdSimplex ℝ ι) (C : ι → Circuit signature n 1)
    (size : ∀ i, (C i).size ≤ s) (neg : ∀ i, (C i).program.cost notCost ≤ q)
    (good : ∀ x, lo ≤ weight x → weight x < lo + D →
      (2 : ℝ) / 3 ≤ ∑ j, p.weights j *
      ((decide ((C j).eval interpretation x 0 = F x)).toNat : ℝ)) :
    b ≤ 6 * (2^q - 1) := by
  have packs : PacksAnd (fun x => F (substitute ρ x)) b g := by
    refine ⟨fun i => .inl (finProdFinEquiv.symm i), fun x => ?_⟩
    rw [blocks]
    simp
  refine bound_of_and packs one hard p (fun i => (C i).comp (substituteCircuit ρ))
    (fun i => ?_) (fun i => ?_) (fun x => ?_)
  · simpa only [Circuit.size_comp, size_substituteCircuit, add_comm] using
      Nat.add_le_add_right (size i) 2
  · simpa only [Circuit.cost_program_comp, cost_program_substituteCircuit, notCost_const,
      zero_add, add_zero] using neg i
  · simpa only [Circuit.eval_comp, eval_substituteCircuit] using
      good (substitute ρ x) (inside x).1 (inside x).2

#print axioms bound_in_band
#print axioms dual_pack
#print axioms bound_of_and
end Cslib.Circuits.Boolean.Host
