import Adapter

/-! From the actual-input conditions alone to a finite bound and a
uniform exclusion of every pair of integer constants C,D. -/
namespace Revisit
open Finset
open scoped Classical
noncomputable section

namespace Model
variable {A I G : Type} [Fintype A] [DecidableEq A] [Fintype I] [DecidableEq I]
  [Fintype G] {k n r m : ℕ} (M : Model A I G k)

include M in
theorem linear (na : Fintype.card A = 2*n) (ni : Fintype.card I = 2^n)
    (log : n ≤ 2^r) (pos : 1 ≤ m) (space : 16*Gap.digit k r (m-1) ≤ n) :
    m * 2^n ≤ 2 * Fintype.card G := by
  obtain ⟨_,mn,kn⟩ := Gap.sizes log space
  by_cases small : Fintype.card G < n*2^n
  · have cap := M.diagram.records.capacity M.diagram.evidence
    obtain ⟨x,hard⟩ := M.diagram.records.hard (6*n) (pairs n k _ _ kn cap small)
    have enough := M.gates
    rw [ni] at enough
    exact Gap.separate (M.paths n na ni x) (M.scan x na ni) ni (by omega)
      (cap.trans (Nat.mul_le_mul_left _ small.le)) hard log pos space
  have := Nat.mul_le_mul_right (2^n) mn
  omega

end Model

def ceiling (n : ℕ) := Nat.find (show ∃ r, n ≤ 2^r from ⟨n,large_power n⟩)

lemma ceiling_spec (n : ℕ) : n ≤ 2^(ceiling n) :=
  Nat.find_spec (show ∃ r, n ≤ 2^r from ⟨n,large_power n⟩)

lemma square (n : ℕ) (h : 7 ≤ ceiling n) : ceiling n * ceiling n ≤ n := by
  have prev : ∀ r : ℕ, 7 ≤ r → r*r ≤ 2^(r-1) := by
    intro r hr
    induction r, hr using Nat.le_induction with
    | base => decide
    | succ r ge ih =>
      have step : (r+1)*(r+1) ≤ r*r*2 := by nlinarith
      apply step.trans
      have eq : r+1-1 = r-1+1 := by omega
      rw [eq,pow_succ]
      exact Nat.mul_le_mul_right _ ih
  have last : 2^(ceiling n - 1) < n := by
    by_contra! yes
    have bad : ceiling n ≤ ceiling n - 1 := Nat.find_min' _ yes
    omega
  exact (prev _ h).trans last.le

namespace Program
variable {G : Type} [Fintype G] {n k m : ℕ} (P : Program (Input n) G)

/-- Any logarithm upper bound r works. Multiplication is over natural numbers. -/
theorem ranges (B : P.Budget k) (ok : P.Exact) {r : ℕ} (log : n ≤ 2^r) (pos : 1 ≤ m)
    (space : 16 * (4^(m-1) * (4*(k+r+2))) ≤ n) :
    m * 2^n ≤ 2 * Fintype.card G := by
  let M : Model (Addr n) (Index n) G k := {
    top := P.expand P.root
    suffix := P.expand
    address := fun i => Sum.elim i i
    closed := fun _ _ _ h => P.closed h ⟨_,rfl⟩
    legal := P.legal B
    correct := fun i x => (ok i i x).trans (if_pos rfl)
  }
  exact M.linear addr_card table_card log pos space

theorem necessary (B : P.Budget k) (ok : P.Exact) {C : ℕ} (small : Fintype.card G ≤ C*2^n) :
    n < 64 * 4^(2*C) * (k + ceiling n + 2) := by
  by_contra! large
  have b := P.ranges B ok (ceiling_spec n) (m := 2*C+1) (by omega) (by
    rw [Nat.add_sub_cancel]
    convert large using 1
    ring)
  rw [Nat.add_mul,one_mul,Nat.mul_assoc] at b
  have := Nat.two_pow_pos n
  omega

theorem noLinear (B : P.Budget k) (ok : P.Exact) (C D : ℕ)
    (few : k ≤ D * ceiling n) (big : 2^(64 * 4^(2*C) * (D+3) + 8) ≤ n) :
    C * 2^n < Fintype.card G := by
  by_contra! small
  have low := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp (big.trans (ceiling_spec n))
  have hi := square n (by omega)
  have cost := P.necessary B ok small
  have base : k + ceiling n + 2 ≤ (D+3)*ceiling n := by rw [Nat.add_mul]; omega
  have bound := cost.trans_le (Nat.mul_le_mul_left _ base)
  rw [← Nat.mul_assoc] at bound
  have more := Nat.mul_le_mul_right (ceiling n)
    (show 64 * 4^(2*C) * (D+3) ≤ ceiling n by omega)
  omega

#check ranges
#check necessary
#check noLinear
#print axioms ranges
#print axioms necessary
#print axioms noLinear
end Program
end
end Revisit
