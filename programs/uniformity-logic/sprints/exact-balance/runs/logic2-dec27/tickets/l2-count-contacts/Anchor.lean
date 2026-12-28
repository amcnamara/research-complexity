import Std

/-!
Use integer evaluations after clearing a fixed denominator to the order
of the graph. C i is the connected count at order i+1, B i the single-anchor
count at that order. A j is the arbitrary unanchored count at order j.
W i k absorbs label choices and the number of anchors on the smaller part.
The graph factorization is a premise. No sign or invertibility of A j for
positive j is required.
-/
namespace Anchor
abbrev Seq := Nat → Int
abbrev Weights := Nat → Nat → Int

def rest (W : Weights) (A C : Seq) (i : Nat) : Int :=
  ((List.range i).map (fun k => W i k * C k * A (i-k))).sum

def factor (W : Weights) (A B C : Seq) : Prop :=
  ∀ i, B i = (↑i+1) * C i + rest W A C i

def table (W : Weights) (A B : Seq) : Nat → Seq
  | 0 => fun _ => 0
  | steps + 1 => fun i =>
    (B i - rest W A (table W A B steps) i) / (↑i+1)

theorem recover (W : Weights) (A B C : Seq) (h : factor W A B C)
    (steps i : Nat) (ready : i < steps) :
    table W A B steps i = C i := by
  induction steps generalizing i with
  | zero => omega
  | succ k ih =>
    have smaller : rest W A (table W A B k) i = rest W A C i := by
      unfold rest
      apply congrArg List.sum
      apply List.map_congr_left
      intro j hj
      have hj' := List.mem_range.mp hj
      rw [ih j (by omega)]
    simp only [table, smaller]
    rw [h i, Int.add_sub_cancel]
    exact Int.mul_ediv_cancel_left _ (by omega)

theorem unique (W : Weights) (A B C D : Seq)
    (h : factor W A B C) (h' : factor W A B D) : C = D := by
  funext i
  exact (recover W A B C h (i+1) i (by omega)).symm.trans
    (recover W A B D h' (i+1) i (by omega))

#print axioms recover
#print axioms unique
end Anchor
