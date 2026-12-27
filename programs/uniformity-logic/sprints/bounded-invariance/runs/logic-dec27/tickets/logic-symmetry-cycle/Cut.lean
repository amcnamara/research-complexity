import Std

namespace CycleCut

variable {V : Type} {n : Nat} {v : Nat → V} {D H : V → V → Prop}

/- The list v starts just after the distinguished arrow, in its direction.
   It is a traversal of the undirected cycle with n+1 vertices. The argument
   uses only the consecutive adjacencies and the closing arrow. -/
theorem successor
    (hn : 2 ≤ n)
    (inj : ∀ i j, i ≤ n → j ≤ n → v i = v j → i = j)
    (back : ∀ x y z, D x z → D y z → x = y)
    (orient : ∀ i, i < n → D (v i) (v (i+1)) ∨ D (v (i+1)) (v i))
    (close : D (v n) (v 0)) : ∀ i, i < n → D (v i) (v (i+1)) := by
  intro i
  induction i with
  | zero =>
    intro h
    rcases orient 0 h with e|e
    · exact e
    · have := inj n 1 (by omega) (by omega) (back _ _ _ close e)
      omega
  | succ i ih =>
    intro h
    rcases orient (i+1) h with e|e
    · exact e
    · have := inj i (i+1+1) (by omega) (by omega)
        (back _ _ _ (ih (by omega)) e)
      omega

theorem delete
    (hn : 2 ≤ n)
    (inj : ∀ i j, i ≤ n → j ≤ n → v i = v j → i = j)
    (all : ∀ x, ∃ i, i ≤ n ∧ v i = x)
    (out : ∀ x y z, D x y → D x z → y = z)
    (back : ∀ x y z, D x z → D y z → x = y)
    (orient : ∀ i, i < n → D (v i) (v (i+1)) ∨ D (v (i+1)) (v i))
    (sub : ∀ x y, H x y → D x y)
    (unique : ∀ x y, H x y → x = v n)
    (cut : H (v n) (v 0)) (x y : V) :
    (D x y ∧ ¬ H x y) ↔ ∃ i, i < n ∧ x = v i ∧ y = v (i+1) := by
  have close := sub _ _ cut
  have step := successor hn inj back orient close
  constructor
  · rintro ⟨e,h⟩
    obtain ⟨i,hi,rfl⟩ := all x
    by_cases last : i = n
    · subst i
      have eq := out _ _ _ e close
      exact (h (eq.symm ▸ cut)).elim
    · have a : i < n := by omega
      exact ⟨i,a,rfl,out _ _ _ e (step i a)⟩
  · rintro ⟨i,hi,rfl,rfl⟩
    refine ⟨step i hi, fun h => ?_⟩
    have := inj i n (by omega) (by omega) (unique _ _ h)
    omega

#print axioms successor
#print axioms delete
end CycleCut
