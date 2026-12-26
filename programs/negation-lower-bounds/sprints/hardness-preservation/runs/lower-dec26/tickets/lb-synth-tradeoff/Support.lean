module
import all Selector
import CslibFrontier.Computability.Circuit.Boolean.HalfCliqueMatching
import CslibFrontier.Computability.Circuit.Boolean.Substitution
import CslibFrontier.Computability.Circuit.Boolean.PackedNegations
import CslibFrontier.Computability.Circuit.Monotone.Clique.Essential
import CslibFrontier.Foundations.Analysis.Convex.StdSimplex
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Pointwise success prices the input support even when the sets of inputs
used by the coin outcomes are different. This also absorbs the ambient
vote cost on the whole transition interval.
-/

open Cslib Cslib.BitString.Graph Cslib.Circuits Cslib.Circuits.Boolean
open Cslib.Circuits.Boolean.Signed Filter Convexity
open Finset

namespace Tradeoff
noncomputable section

variable {n s v k : ℕ} {ι : Type} [Fintype ι]

private def succeeds (p : StdSimplex ℝ ι) (C : ι → Circuit signature n 1)
    (F : BooleanFunction n) : Prop :=
  ∀ x, (2 : ℝ)/3 ≤ ∑ i, p.weights i *
    ((decide ((C i).eval interpretation x 0 = F x)).toNat : ℝ)

/-- Both answers on a sensitive pair are correct with mass at least 1/3. -/
theorem oneEdge (p : StdSimplex ℝ ι) (C : ι → Circuit signature n 1)
    (F : BooleanFunction n) (ok : succeeds p C F)
    (j : Fin n) (hj : EssentialAt F j) :
    (1 : ℝ)/3 ≤ ∑ i, p.weights i * (if j ∈ (C i).inputSupport then 1 else 0) := by
  obtain ⟨x,y,agree,diff⟩ := hj
  have add := add_le_add (ok x) (ok y)
  rw [← sum_add_distrib] at add
  have bound : (2 : ℝ)/3 + 2/3 ≤
      ∑ i, (p.weights i + p.weights i * (if j ∈ (C i).inputSupport then 1 else 0)) := by
    apply add.trans
    refine sum_le_sum fun i _ => ?_
    have both (a : (C i).eval interpretation x 0 = F x)
        (b : (C i).eval interpretation y 0 = F y) : j ∈ (C i).inputSupport := by
      have ess : EssentialAt ((C i).eval interpretation) j := by
        refine ⟨x,y,agree,fun h => diff ?_⟩
        rw [← a,← b,h]
      have hc : (C i).Computes interpretation ((C i).eval interpretation) := fun _ => rfl
      exact ess.mem_support hc.dependsOn
    have pi := p.weights_nonneg i
    by_cases a : (C i).eval interpretation x 0 = F x <;>
      by_cases b : (C i).eval interpretation y 0 = F y <;>
      by_cases h : j ∈ (C i).inputSupport <;>
      first | exact (h (both a b)).elim | simp [a,b,h,pi]
  rw [sum_add_distrib,p.total_of_fintype] at bound
  linarith

/-- A one-output coin mixture has the same linear-order size requirement. -/
theorem support (p : StdSimplex ℝ ι) (C : ι → Circuit signature n 1)
    (F : BooleanFunction n) (ok : succeeds p C F) (essential : ∀ j, EssentialAt F j)
    (size : ∀ i, (C i).size ≤ s) : n ≤ 3 * (s+1) := by
  have h : (n : ℝ) * (1/3) ≤ (s:ℝ)+1 := by
    calc
      _ = ∑ _ : Fin n, (1:ℝ)/3 := by simp
      _ ≤ ∑ j : Fin n, ∑ i, p.weights i *
          (if j ∈ (C i).inputSupport then 1 else 0) :=
            sum_le_sum fun j _ => oneEdge p C F ok j (essential j)
      _ = ∑ i, p.weights i * ((C i).inputSupport.card:ℝ) := by
        rw [sum_comm]
        refine sum_congr rfl fun i _ => ?_
        rw [← mul_sum]
        generalize (C i).inputSupport = t
        simp
      _ ≤ ∑ i, p.weights i * ((s:ℝ)+1) := by
        refine sum_le_sum fun i _ => mul_le_mul_of_nonneg_left ?_ (p.weights_nonneg _)
        have a := (C i).card_inputSupport_le_size (C i).fanInAtMost_two
        have b := size i
        norm_num at a
        exact_mod_cast (show (C i).inputSupport.card ≤ s+1 by omega)
      _ = _ := by rw [← sum_mul, p.total_of_fintype, one_mul]
  exact_mod_cast (show (n:ℝ) ≤ 3 * ((s:ℝ)+1) by linarith)

theorem projected (hk : 2 ≤ k) (hkv : k ≤ v) (p : StdSimplex ℝ ι)
    (C : ι → Circuit signature n 1) (F : BooleanFunction n)
    (w : Fin n → Fin (edgeCount v) ⊕ Bool)
    (proj : ∀ x, F (substitute w x) = clique v k x)
    (good : succeeds p C F) (size : ∀ i, (C i).size ≤ s) :
    edgeCount v ≤ 3*(s+3) := by
  let D := fun i => (C i).comp (substituteCircuit w)
  refine support (s := s+2) p D (clique v k) ?_ ?_ ?_
  · intro x
    simpa only [D, Circuit.eval_comp, eval_substituteCircuit, proj] using good (substitute w x)
  · intro j
    obtain ⟨x,y,same,diff⟩ := Cslib.Circuits.Monotone.essentialAt_clique hk hkv j
    exact ⟨x,y,same,fun e => diff (funext fun _ => e)⟩
  · intro i
    have a := size i
    simp only [D,Circuit.size_comp,size_substituteCircuit]
    omega

#print axioms oneEdge
#print axioms support
#print axioms projected


/-- Lose a fixed power in the size, even when the target is padded by 32. -/
theorem cost {q N : ℕ} (small : 2^q ≤ N) (width : N ≤ 3*(s+3)) (pad : n ≤ 32*N) :
    voteCost n s q < (s+3)^74 := by
  let H := s+3
  let R := 64 * (n+1) * 2^4 * 2^q
  have large : 2 ≤ H := by unfold H; omega
  have p : 0 < H := by omega
  have hq := Nat.lt_two_pow_self (n := q)
  have top : s+q+1 ≤ 6*H := by unfold H; omega
  have r : R ≤ 2^19 * H^2 := calc
    R ≤ 64 * (97*H) * 2^4 * (3*H) := by
      unfold R H
      gcongr <;> omega
    _ = 297984 * H^2 := by ring
    _ ≤ 2^19 * H^2 := by gcongr; norm_num
  have p₂ : 0 < H^2 := Nat.pow_pos p
  have r' : R+1 ≤ 2^20 * H^2 := by omega
  have h₁ : H^3 ≤ H^6 := Nat.pow_le_pow_right p (by decide)
  have h₂ : 0 < H^6 := Nat.pow_pos p
  change R*(s+q+1)+40*(R+1)^3+4+2 < H^74
  calc
    _ ≤ 2^19 * H^2 * (6*H) + 40 * (2^20 * H^2)^3 + 4 + 2 := by gcongr
    _ = 3145728 * H^3 + 46116860184273879040 * H^6 + 6 := by ring
    _ < 2^68 * H^6 := by omega
    _ ≤ H^68 * H^6 := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left large _)
    _ = H^74 := (pow_add H 68 6).symm

/-- One power and one seed exponent for all budgets and projections.
Size s includes constants as in CF. For free constants use s+2. -/
theorem tradeoff :
    ∃ c : ℕ, 0 < c ∧ ∀ᶠ m : ℕ in atTop,
    ∀ (v k q n s : ℕ), 8*m ≤ v → (k = v/2 ∨ k = (v+1)/2) →
      192*m*2^q ≤ edgeCount v → n ≤ 32 * edgeCount v →
      ∀ (F : BooleanFunction n) (w : Fin n → Fin (edgeCount v) ⊕ Bool),
      (∀ y, F (substitute w y) = clique v k y) →
      ∀ {ι : Type} [Fintype ι] (p : StdSimplex ℝ ι) (C : ι → Circuit signature n 1),
      (∀ i, (C i).size ≤ s) → (∀ i, (C i).program.cost notCost ≤ q) →
      (∀ x, (2 : ℝ)/3 ≤ ∑ i, p.weights i *
        ((decide ((C i).eval interpretation x 0 = F x)).toNat : ℝ)) →
      edgeCount v ≤ 3*(s+3) ∧ 2^(m/c) < (s+3)^74 := by
  obtain ⟨c,hc,bound⟩ := vote
  refine ⟨c,hc,?_⟩
  filter_upwards [bound, eventually_ge_atTop 3] with m hm lower
  intro v k q n s fits half number pad F w proj ι _ p C size neg good
  have width := projected (by omega : 2 ≤ k) (by omega : k ≤ v) p C F w proj good size
  have small : 2^q ≤ edgeCount v :=
    le_trans (Nat.le_mul_of_pos_left _ (by omega : 0 < 192*m)) number
  exact ⟨width,(hm v k q n s fits half number F w proj p C size neg good).trans
    (cost small width pad)⟩

#print axioms cost
#print axioms tradeoff
end
end Tradeoff
