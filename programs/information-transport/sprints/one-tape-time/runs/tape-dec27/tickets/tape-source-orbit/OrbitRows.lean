import Distribution

/-!
Count all the address wiring, packed polynomial and unchanged lane
in Adaptive.Circuit. The matrix may even be singular. Only its action
on the padded row address is relevant.
-/

namespace OrbitRows
open Adaptive Finset
open scoped Classical
noncomputable section
variable {F : Type} [Field F] [Algebra Bit F] {n p r g m : ℕ}
  (B : Basis (Fin n) Bit F) (A : Fin n → Fin n → Bit)

def row (p : ℕ) (i : Fin (2^n)) : F :=
  B.equivFun.symm fun j => ∑ k, A j k * B.coord k (rowPoint B p i)

theorem matrixCost (p : ℕ) :
    ∃ t, Build (init (ordinary n)) (4*n^2) t ∧ Has B t (row B A p) := by
  let s := init (ordinary n)
  have z : (0 : Wire (2^n)) ∈ s := by simp [s,init]
  have one (j : Fin n) (_ : j ∈ univ) (t : Store (2^n)) (st : s ⊆ t) :
      ∃ u, Build t (4*n) u ∧ coordWire B (row B A p) j ∈ u := by
    let w (k : Fin n) : Wire (2^n) := fun i => A j k * B.coord k (rowPoint B p i)
    have eq : coordWire B (row B A p) j = ∑ k, w k := by
      funext i
      simp only [coordWire,row,Finset.sum_apply,w]
      exact congrFun (B.equivFun.apply_symm_apply _) j
    rw [eq,show 4*n = 4*(univ : Finset (Fin n)).card by simp]
    apply wireSum _ _ (st z)
    intro k _
    rcases binary (A j k) with h|h
    · simp only [w,h,zero_mul]
      exact st z
    · simp only [w,h,one_mul]
      exact st (rowWires B p k)
  obtain ⟨t,bt,wt⟩ := batch univ _ (fun _ => 4*n) one
  refine ⟨t,?_,fun j => wt j (mem_univ _)⟩
  simp only [sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul,Nat.cast_id] at bt
  rw [show 4*n^2 = n*(4*n) by ring]
  exact bt

def table (hp : 2^p ≤ n) (a : Fin (g*r) → F) : Word (2^n) :=
  fun i => readBit (B.coord (lane hp i) (evaluate a (row B A p) i))

theorem rowsCost {gen : F} (power : ∀ j, B j = gen ^ (j : Fin n).val)
    (hp : 2^p ≤ n) (gn : g ≤ n) (gr : 2^g ≤ r) (a : Fin (g*r) → F) :
    table B A hp a ∈ yes (ordinary n) (4*n^2 + 38*n^2*r + 7*n^2) := by
  obtain ⟨s,u,x⟩ := matrixCost B A p
  obtain ⟨t,v,y⟩ := packed power (u.sub (by simp [init])) (u.sub (by simp [init])) x gn gr a
  obtain ⟨w,z,o⟩ := multiplex (u.sub.trans v.sub) hp y
  exact mem_image.mpr ⟨_,mem_biUnion.mpr ⟨w,reachable.mpr ((u.thenDo v).thenDo z),o⟩,rfl⟩

theorem orbitYES {gen : F} (power : ∀ j, B j = gen ^ (j : Fin n).val)
    (window : Window (2^n) n m) (hp : 2^p ≤ n)
    (a : Fin (Nat.log 2 (roundCount n m) * roundCount n m) → F) :
    table B A hp a ∈ yes (ordinary n) m := by
  obtain ⟨_,gn,_⟩ := logBudget window
  have hn := window.1
  have rp : 0 < roundCount n m := lt_of_lt_of_le (by positivity) (manyBlocks window)
  have small := rowsCost B A power hp gn (Nat.pow_log_le_self 2 rp.ne') a
  obtain ⟨v,mem,eq⟩ := mem_image.mp small
  obtain ⟨w,b,o⟩ := mem_biUnion.mp mem
  have bound : 4*n^2 + 38*n^2*roundCount n m + 7*n^2 ≤ m := by
    have sz : 64*n^2*roundCount n m ≤ m := by rw [mul_comm]; exact Nat.div_mul_le_self _ _
    linarith only [sz,Nat.le_mul_of_pos_right (n^2) rp,Nat.zero_le (n^2)]
  exact mem_image.mpr ⟨v,mem_biUnion.mpr ⟨w,reachable.mpr ((reachable.mp b).pad bound),o⟩,eq⟩

end
end OrbitRows
#print axioms OrbitRows.matrixCost
#print axioms OrbitRows.rowsCost
#print axioms OrbitRows.orbitYES
