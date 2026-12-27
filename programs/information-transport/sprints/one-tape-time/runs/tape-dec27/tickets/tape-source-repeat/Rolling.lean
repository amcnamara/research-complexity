import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Tactic.Ring

/-!
Evaluate a scaled block interpolant with two registers.
The point may be a node. The same scale works on every coset.
-/
namespace RepeatDonor
open Polynomial Finset
open scoped Classical
noncomputable section
variable {F : Type} [Field F]

def runProd (S : Finset F) (b : F) := ∏ a ∈ S, (b-a)
def runSum (S : Finset F) (y : F → F) (b : F) :=
  ∑ a ∈ S, y a * runProd (S.erase a) b

theorem start (y : F → F) (b : F) :
    runProd ∅ b = 1 ∧ runSum ∅ y b = 0 := by simp [runProd,runSum]

theorem push {S : Finset F} {a : F} (ha : a ∉ S) (y : F → F) (b : F) :
    runProd (insert a S) b = (b-a)*runProd S b ∧
    runSum (insert a S) y b = (b-a)*runSum S y b + y a*runProd S b := by
  refine ⟨prod_insert ha,?_⟩
  rw [runSum, sum_insert ha, erase_insert ha, runSum, mul_sum, add_comm]
  congr 1
  apply sum_congr rfl
  intro i hi
  have ne : i ≠ a := ne_of_mem_of_not_mem hi ha
  have out : a ∉ S.erase i := fun h => ha (mem_of_mem_erase h)
  rw [erase_insert_of_ne ne.symm, runProd, prod_insert out, runProd]
  ring

/-- S is a translate of the additive group with elements V. -/
def coset (S V : Finset F) :=
  ∀ a ∈ S, ∀ b, a-b ∈ V ↔ b ∈ S

def factor (V : Finset F) := ∏ t ∈ V.erase 0, t

theorem factorNe (V : Finset F) : factor V ≠ 0 :=
  prod_ne_zero_iff.mpr fun _ h => (mem_erase.mp h).1

theorem common {S V : Finset F} (h : coset S V) {a : F} (ha : a ∈ S) :
    runProd (S.erase a) a = factor V := by
  apply prod_bij (fun b _ => a-b)
  · intro b hb
    obtain ⟨ne,m⟩ := mem_erase.mp hb
    exact mem_erase.mpr ⟨sub_ne_zero.mpr ne.symm,(h a ha b).mpr m⟩
  · intro b _ c _ eq
    exact sub_right_inj.mp eq
  · intro t ht
    obtain ⟨ne,m⟩ := mem_erase.mp ht
    have e : a-(a-t) = t := sub_sub_cancel _ _
    refine ⟨a-t,mem_erase.mpr ⟨?_,(h a ha _).mp (by rw [e]; exact m)⟩,e⟩
    intro eq
    rw [eq,sub_self] at e
    exact ne e.symm
  · exact fun _ _ => rfl

def poly (S : Finset F) (y : F → F) := Lagrange.interpolate S id y

theorem scaled {S V : Finset F} (h : coset S V) (y : F → F) (b : F) :
    runSum S y b = factor V * (poly S y).eval b := by
  rw [poly,Lagrange.interpolate_apply,eval_finset_sum,mul_sum,runSum]
  apply sum_congr rfl
  intro a ha
  simp only [eval_mul,eval_C,Lagrange.basis,eval_prod,Lagrange.basisDivisor,
    eval_sub,eval_X,id_eq,prod_mul_distrib,prod_inv_distrib]
  have e := common h ha
  unfold runProd at e ⊢
  rw [e]
  have pos := factorNe V
  calc
    _ = factor V * (factor V)⁻¹ * (y a * ∏ i ∈ S.erase a, (b-i)) := by
      rw [mul_inv_cancel₀ pos,one_mul]
    _ = _ := by ring

theorem repeatPoly {S : Finset F} {p : F[X]} (low : p.degree < S.card) :
    poly S (fun i => p.eval i) = p :=
  (Lagrange.eq_interpolate (v := id) Function.injective_id.injOn low).symm

theorem compare {S U V : Finset F} (hs : coset S V) (hu : coset U V)
    (x y : F → F) (b : F) :
    runSum S x b = runSum U y b ↔ (poly S x).eval b = (poly U y).eval b := by
  rw [scaled hs,scaled hu]
  exact mul_right_inj' (factorNe V)

end
end RepeatDonor

#print axioms RepeatDonor.push
#print axioms RepeatDonor.common
#print axioms RepeatDonor.scaled
#print axioms RepeatDonor.repeatPoly
#print axioms RepeatDonor.compare
