import Tails

/-! Adapt Transitions.lean in sb-unlimited-seeds at
6b042ddbdd56b3a63e49e117e84c86b8c81e6cab. Both the thinness threshold
and the minimum dimension contain A. Cancel it before summing over groups. -/
namespace Critical
open Finset RareTransition
variable {I V : Type} [DecidableEq I] [DecidableEq V]

def mass (j : ℕ) := 2^(j+1)

/-- A population of C completions entering a fixed history and a set W
of those reaching one destination with thin restriction. -/
structure Projection (W : Finset I) (C m A : ℕ) where
  pos : 0 < A
  f : ℕ
  many : 2^31 * A * m^4 ≤ f
  bits : I → Word (Fin f)
  centres : Finset (Word (Fin f))
  inside : ∀ i ∈ W, bits i ∈ centres
  fair : ∀ x ∈ centres, (W.filter fun i => bits i = x).card * 2^f ≤ C
  thin : ∀ x ∈ centres,
    (centres.filter fun y => y ≠ x ∧ (diff x y).card ≤ 2).card < 4096*A

omit [DecidableEq I] in
theorem spread {W : Finset I} {C m A : ℕ} (P : Projection W C m A) :
    W.card * (2^19 * m^4) ≤ C := by
  have packed := packing P.centres (4096*A) P.thin
  rw [Fintype.card_fin] at packed
  have part : W.card * 2^P.f ≤ P.centres.card * C := by
    rw [card_eq_sum_card_fiberwise (s := W) (f := P.bits) (t := P.centres)
      (fun _ hw => P.inside _ hw),sum_mul]
    exact (sum_le_card_nsmul _ _ _ P.fair).trans_eq (by simp)
  have apos := P.pos
  apply Nat.le_of_mul_le_mul_right (c := 2^P.f * (4096*A)) _ (by positivity)
  calc
    _ = W.card * 2^P.f * (2^31 * A * m^4) := by ring
    _ ≤ P.centres.card * C * (P.f+1) := Nat.mul_le_mul part (by have := P.many; omega)
    _ = (P.centres.card * (P.f+1)) * C := by ring
    _ ≤ (2^P.f * (4096*A)) * C := Nat.mul_le_mul_right _ packed
    _ = _ := mul_comm _ _

/-- At a source, all the uncovered destination sets for positive groups.
Index j here represents group j+1 in the hand proof. -/
structure Exceptions (E : Finset I) (C A : ℕ) (V : Type) [DecidableEq V] where
  groups : ℕ
  dest : ℕ → Finset V
  paths : ℕ → V → Finset I
  residual : ∀ j < groups, (dest j).card ≤ (mass j)^3
  projection : ∀ j < groups, ∀ v ∈ dest j, Projection (paths j v) C (mass j) A
  covers : E ⊆ (range groups).biUnion fun j => (dest j).biUnion (paths j)

theorem geometric (a : ℕ → ℕ) (C J : ℕ)
    (price : ∀ j < J, a j * mass j ≤ C) : ∑ j ∈ range J, a j ≤ C := by
  suffices (∑ j ∈ range J, a j)*2^J + C ≤ C*2^J by
    exact Nat.le_of_mul_le_mul_right (by exact (Nat.le_add_right _ _).trans this)
      (by positivity)
  induction J with
  | zero => simp
  | succ j ih =>
    have h := ih (fun i hi => price i (by omega))
    have p := price j (by omega)
    rw [mass, pow_succ] at p
    rw [sum_range_succ,pow_succ]
    linarith

theorem rate {E : Finset I} {C factor : ℕ} (A : Exceptions E C factor V) :
    E.card * 2^18 ≤ C := by
  let M := fun j => (A.dest j).biUnion (A.paths j)
  have step (j) (hj : j < A.groups) : (M j).card * 2^19 * mass j ≤ C := by
    let m := mass j
    have ub : (M j).card * (2^19 * m^4) ≤ m^3 * C := by
      refine (Nat.mul_le_mul_right _ card_biUnion_le).trans ?_
      rw [sum_mul]
      exact (sum_le_card_nsmul _ _ C (fun v hv => spread (A.projection j hj v hv))).trans
        (by simpa using Nat.mul_le_mul_right C (A.residual j hj))
    apply Nat.le_of_mul_le_mul_left (c := m^3) _ (by unfold m mass; positivity)
    calc
      _ = (M j).card * (2^19 * m^4) := by unfold m; ring
      _ ≤ _ := ub
  have total := geometric (fun j => (M j).card * 2^19) C A.groups step
  rw [← sum_mul] at total
  exact (Nat.mul_le_mul ((card_le_card A.covers).trans card_biUnion_le)
    (show 2^18 ≤ (2:ℕ)^19 by decide)).trans total

variable {H B : Type} [Fintype I] [Fintype H] [DecidableEq H]
  [Fintype B] [DecidableEq B]

theorem losses (k factor : ℕ) (hk : 16 ≤ k) (nb : Fintype.card B ≤ 2^k+1)
    (E : B → ℕ → Finset I) (h : B → ℕ → I → H)
    (data : ∀ b, ∀ l < k, ∀ a, Exceptions ((E b l).filter fun i => h b l i = a)
      (univ.filter fun i => h b l i = a).card factor V)
    (past : ∀ b, ∀ l < k, ∀ r < l, ∀ i ∈ E b r, ∀ j, h b l i = h b l j → j ∈ E b r)
    (choose : I → B) :
    32 * (∑ i, ((range k).filter fun l => i ∈ E (choose i) l).card)
      ≤ 9 * Fintype.card I * k :=
  bins k hk nb E h (fun b l hl a => rate (data b l hl a)) past choose

#print axioms spread
#print axioms losses
end Critical
