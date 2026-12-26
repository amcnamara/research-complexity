import Std

namespace TraceCounts

/-- Total outside input to a suffix of the shared levels bounds
    twice the number of vertices at its initial level. -/
theorem layer (incoming outgoing width low ports : Nat)
    (cross : 2 * width ≤ incoming) (flow : incoming ≤ outgoing)
    (cap : outgoing ≤ low + ports) (small : low ≤ ports) :
    width ≤ ports := by omega

theorem sumLayers (xs : List Nat) (a : Nat) (h : ∀ x ∈ xs, x ≤ a) :
    xs.sum ≤ xs.length * a := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have h1 := h x List.mem_cons_self
    have h2 := ih (fun y hy => h y (List.mem_cons_of_mem x hy))
    rw [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

/-- Count an internal gate only once. The first inequality counts all
    selected arcs by their sources, then by their destinations. -/
theorem traceBudget (xs : List Nat) (low ports read degree : Nat)
    (arcs : 2*(low + xs.sum) ≤ low + 2*xs.sum + ports)
    (layers : ∀ x ∈ xs, x ≤ ports)
    (localUse : ports ≤ read * degree) :
    low + xs.sum ≤ (xs.length + 1) * (read * degree) := by
  have h := sumLayers xs ports layers
  have h' := Nat.mul_le_mul_left xs.length localUse
  rw [Nat.succ_mul]
  omega

#print axioms layer
#print axioms sumLayers
#print axioms traceBudget
end TraceCounts
