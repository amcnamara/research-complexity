import Std.Tactic

/-!
Signs are encoded by the bilinear bit. The two integer inputs to the
split are T(E) − T(complement E) on the two auxiliary words. Summing
over any finite list allows repetitions for integer weights.
-/
namespace LawPair

variable {I : Type}

def total (xs : List I) (f : I → Int) := (xs.map f).sum

def signed (b : Bool) (v : Int) := if b then -v else v

def score (b : Bool) (w y : Int) := if b then -y else w

theorem split (xs : List I) (bit : I → Bool) (w y : I → Int) :
    2 * total xs (fun i => score (bit i) (w i) (y i)) =
      total xs (fun i => w i - y i) +
      total xs (fun i => signed (bit i) (w i)) +
      total xs (fun i => signed (bit i) (y i)) := by
  unfold total score signed
  induction xs with
  | nil => simp
  | cons i xs ih =>
    cases e : bit i <;> simp only [List.map_cons, List.sum_cons, e,
      Bool.false_eq_true, if_false, if_true] <;> omega

/-- Pointwise comparison on an edge with its two orientations. -/
theorem onEdge (tw ty cw cy : Int) (h : tw ≤ ty) (hc : cy ≤ cw) :
    tw - cw ≤ ty - cy := by omega

theorem compareEdges (xs : List I) (w y : I → Int)
    (good : ∀ i ∈ xs, w i ≤ y i) :
    total xs (fun i => w i - y i) ≤ 0 := by
  unfold total
  induction xs with
  | nil => simp
  | cons i xs ih =>
    have first := good i (by simp)
    have rest := ih (fun j hj => good j (List.mem_cons_of_mem i hj))
    rw [List.map_cons, List.sum_cons]
    omega

/-- Main estimate with marginal mismatch and sign bounds left as inputs.
    Use a common denominator for the two laws and the edge law.
    Setting dw and dy to zero gives the selectable gap.
-/
theorem bound (xs es : List I) (bit : I → Bool) (w y : I → Int)
    (c dw dy : Int)
    (cw : total xs (fun i => signed (bit i) (w i)) ≤ c)
    (cy : total xs (fun i => signed (bit i) (y i)) ≤ c)
    (good : ∀ i ∈ es, w i ≤ y i)
    (shift : total xs (fun i => w i - y i) ≤
      total es (fun i => w i - y i) + dw + dy) :
    2 * total xs (fun i => score (bit i) (w i) (y i)) ≤ 2*c + dw + dy := by
  rw [split]
  have := compareEdges es w y good
  omega

#print axioms split
#print axioms onEdge
#print axioms compareEdges
#print axioms bound

end LawPair
