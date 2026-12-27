import Forms

/-!
Keep the size K of the December source unchanged. Shorter groups in
the circuit keep every subset table within the bill, even when g ≈ n.
-/
namespace RepeatDonor
open Adaptive Finset
open scoped Classical
noncomputable section
variable {F : Type} [Field F] [Algebra Bit F] {n d L N m r g p : ℕ}
    {B : Basis (Fin n) Bit F} (f : Forms B d L) {s : Store N} {x : Fin N → F}

theorem evaluateGroups (hz : (0 : Wire N) ∈ s) (tab : ready f s x m)
    (pow : Has B s (fun i => x i ^ m)) (u : ℕ) :
    ∀ a : Fin (m*u) → F, ∃ t, Build s (u*(2*L+4*n)) t ∧ Has B t (evaluate a x) := by
  induction u with
  | zero =>
    rw [mul_zero,zero_mul]
    intro a
    refine ⟨s,.zero,?_⟩
    intro j
    have empty : coordWire B (evaluate a x) j = 0 := by funext i; simp [coordWire,evaluate]
    exact empty.symm ▸ hz
  | succ u ih =>
    rw [Nat.mul_succ, add_comm (m*u) m]
    intro a
    obtain ⟨t,b,tail⟩ := ih (fun j => a (Fin.natAdd m j))
    have next : ready f t x m := fun z => b.sub (tab z)
    obtain ⟨v,c,head⟩ := groupCost f (b.sub hz) next (fun j => a (Fin.castAdd (m*u) j))
    obtain ⟨w,e,mul⟩ := f.multiply (c.sub (b.sub hz)) (tail.lift c.sub)
      (pow.lift (b.sub.trans c.sub))
    obtain ⟨z,l,total⟩ := fieldPlus (head.lift e.sub) mul
    rw [separate]
    refine ⟨z,?_,total⟩
    rw [show (u+1)*(2*L+4*n) = u*(2*L+4*n)+L+L+4*n by ring]
    exact ((b.thenDo c).thenDo e).thenDo l

theorem groupWidth (large : 2 ≤ g) (fit : 2^g ≤ r) :
    2*(g*r) ≤ (g/2)*(6*r) ∧ (g/2)*2^(g/2) ≤ r ∧ g/2 ≤ r := by
  have a : g/2 ≤ 2^(g/2) := (Nat.lt_two_pow_self).le
  have c : 2^(g/2) ≤ 2^g := Nat.pow_le_pow_right (by decide) (by omega)
  have b : g ≤ 3*(g/2) := by omega
  refine ⟨?_,?_,by omega⟩
  · linarith only [Nat.mul_le_mul_right r b]
  · apply (Nat.mul_le_mul_right _ a).trans
    rw [← pow_add]
    exact (Nat.pow_le_pow_right (by decide) (show g/2+g/2 ≤ g by omega)).trans fit

include f in
theorem piece (hz : (0 : Wire N) ∈ s) (hu : (1 : Wire N) ∈ s) (hx : Has B s x)
    (large : 2 ≤ g) (fit : 2^g ≤ r) (rank : d ≤ L) (wide : n ≤ L)
    (a : Fin ((g/2)*(6*r)) → F) :
    ∃ t, Build s (42*r*L) t ∧ Has B t (evaluate a x) := by
  obtain ⟨_,c,le⟩ := groupWidth large fit
  obtain ⟨t,u,pow,sums⟩ := prepare f hz hu hx (g/2)
  obtain ⟨v,tbl,ready⟩ := allSums f (u.sub hz) sums
  obtain ⟨w,done,hw⟩ := evaluateGroups f (tbl.sub (u.sub hz)) ready (pow.lift tbl.sub) (6*r) a
  refine ⟨w,((u.thenDo tbl).thenDo done).pad ?_,hw⟩
  linarith only [Nat.mul_le_mul_right L le,Nat.mul_le_mul rank c,Nat.mul_le_mul_left r wide]

include f in
theorem pieceTable (hp : 2^p ≤ n) (large : 2 ≤ g) (fit : 2^g ≤ r)
    (rank : d ≤ L) (wide : n ≤ L) (a : Fin ((g/2)*(6*r)) → F) :
    rowTable B hp a ∈ yes (ordinary n) (42*r*L+7*n^2) := by
  obtain ⟨t,b,powers⟩ := piece f (by simp [init]) (by simp [init]) (rowWires B p)
    large fit rank wide a
  obtain ⟨u,h,out⟩ := multiplex b.sub hp powers
  exact mem_image.mpr ⟨_,mem_biUnion.mpr ⟨u,reachable.mpr (b.thenDo h),out⟩,rfl⟩

end
end RepeatDonor
#print axioms RepeatDonor.evaluateGroups
#print axioms RepeatDonor.groupWidth
#print axioms RepeatDonor.piece
#print axioms RepeatDonor.pieceTable
