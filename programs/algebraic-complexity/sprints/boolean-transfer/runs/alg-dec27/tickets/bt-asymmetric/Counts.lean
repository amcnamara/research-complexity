import Std

/-!
Counting identities used for an asymmetric price on the matching rectangle.
All variables count vertices, edges or incidences. Real weights, existence
of the graph families, and the rank bounds are outside these declarations.
-/
namespace MatchingPrice

/-- The non-pair part has a vertices, h components and e edges. -/
theorem small_part (a h e b : Nat)
    (sizes : 3*h ≤ a) (connected : a ≤ e+h) (excess : 2*e = a+2*b) :
    h ≤ 2*b ∧ a ≤ 6*b ∧ e ≤ 4*b ∧ a ≤ h+4*b := by
  omega

/-- The selected shore contains an odd number of non-pair vertices.
The counts i and j are the matched pairs internal to the shore in the
whole row and in the outside pairs of the column respectively. -/
theorem different (c q i j u : Nat)
    (count : c + 2*i = q + 2*j + (2*u+1)) :
    c ≠ q := by
  omega

/-- Twice the feature sum for the conditional row count. hCross counts
used crossing pairs, hSame used noncrossing pairs and outSame new
noncrossing edges. incidence counts non-pair incidences not covered
by edges of the column's non-pair graph. -/
def charge (c q hCross hSame outSame incidence pairs : Nat) : Nat :=
  if q < c then
    2*((c-q-1) + (q-hCross) + outSame)
  else
    2*((q-c-1) + (c-hCross) + (pairs-q-hSame)) + incidence

theorem exact_charge (c q hCross hSame outSame incidence pairs : Nat)
    (m a hCore D : Nat)
    (ne : c ≠ q)
    (common : hCross ≤ q) (used : hCross ≤ c)
    (same : hSame + q ≤ pairs)
    (crossing : D + hCross = c + outSame)
    (matching : m = D + hCross + hSame + hCore)
    (vertices : 2*m = 2*pairs + a)
    (degree : a = 2*hCore + incidence) :
    charge c q hCross hSame outSame incidence pairs + 2 = 2*D := by
  unfold charge
  split <;> omega

/-- In the padded lower test, the core has k vertices and e edges.
The column deletes cut edges from the core, retaining f edges.
This budget is valid even when the excess would be negative. -/
theorem sparse_budget (k e f : Nat) (degree : 2*e ≤ 3*k) (kept : f ≤ e) :
    2*f ≤ k + 2*k := by
  omega

#print axioms small_part
#print axioms different
#print axioms exact_charge
#print axioms sparse_budget
end MatchingPrice
