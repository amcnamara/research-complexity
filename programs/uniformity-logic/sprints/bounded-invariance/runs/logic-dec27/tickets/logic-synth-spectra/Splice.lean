import Std

/- The directed splice in paths.md, Step 4. A cycle is listed starting at v,
   with final vertex u and closing edge (u,v). The lists need no enumeration
   of the ambient carrier. Apply again to the other relation on a shared
   cycle, reorienting its ports when that relation traverses it backwards. -/
namespace SuccessorSplice
variable {α : Type}

def arcs : List α → List (α × α)
  | [] => []
  | [_] => []
  | x :: y :: rest => (x,y) :: arcs (y :: rest)

theorem splitAtVertex (left : List α) (x : α) (right : List α) :
    arcs (left ++ x :: right) = arcs (left ++ [x]) ++ arcs (x :: right) := by
  induction left with
  | nil => simp [arcs]
  | cons y ys ih =>
    cases ys with
    | nil => simp [arcs]
    | cons z zs =>
      simp only [List.cons_append, arcs] at ih ⊢
      rw [ih]

variable (pre core post : List α) (a b u v : α)

def joined : List α := pre ++ a :: v :: (core ++ u :: b :: post)

-- The only two edges removed are the path edge (a,b) and cycle edge (u,v).
-- All interior arcs occur in the new list with the same orientation.
theorem spliceEdges :
    arcs (pre ++ a :: b :: post) =
      arcs (pre ++ [a]) ++ (a,b) :: arcs (b :: post) ∧
    arcs (v :: (core ++ [u,v])) =
      arcs (v :: (core ++ [u])) ++ [(u,v)] ∧
    arcs (joined pre core post a b u v) =
      arcs (pre ++ [a]) ++ (a,v) ::
        (arcs (v :: (core ++ [u])) ++ (u,b) :: arcs (b :: post)) := by
  refine ⟨?_, ?_, ?_⟩
  · exact splitAtVertex pre a (b :: post)
  · exact splitAtVertex (v :: core) u [v]
  · unfold joined
    rw [splitAtVertex pre a]
    conv => lhs; rhs; rw [arcs]
    have inner : arcs (v :: (core ++ u :: b :: post)) =
        arcs (v :: (core ++ [u])) ++ arcs (u :: b :: post) :=
      splitAtVertex (v :: core) u (b :: post)
    rw [inner]
    rfl

theorem spliceVertices :
    (joined pre core post a b u v).Perm
      ((pre ++ a :: b :: post) ++ (v :: (core ++ [u]))) := by
  have swap : ((v :: (core ++ [u])) ++ b :: post).Perm
      ((b :: post) ++ v :: (core ++ [u])) := List.perm_append_comm
  simpa [joined] using (swap.cons a).append_left pre

theorem spliceSimple
    (disjointSimple : ((pre ++ a :: b :: post) ++ (v :: (core ++ [u]))).Nodup) :
    (joined pre core post a b u v).Nodup ∧
    (joined pre core post a b u v).length =
       (pre ++ a :: b :: post).length + (v :: (core ++ [u])).length := by
  have perm := spliceVertices pre core post a b u v
  exact ⟨perm.nodup_iff.mpr disjointSimple, perm.length_eq.trans (List.length_append)⟩

#print axioms spliceEdges
#print axioms spliceVertices
#print axioms spliceSimple
end SuccessorSplice
