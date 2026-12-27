import Jump

/-!
Comparison with two global start layers. They can depend on the
seed. Individual inputs may use only one of the two.
-/

namespace FullRead.Machine
variable {n : ℕ} {S : Type} (M : Machine n S)

def Fixed (p q : ℕ) : Prop :=
  ∀ (z : Input n) t, t < len n → (t = 0 ∨ M.address z (t-1)) →
    ¬M.address z t → t = p ∨ t = q

def reportFixed (p q : ℕ) (V : Table n) : Jump n S × Jump n S :=
  (M.jump V p,M.jump V q)

theorem fixed_equal {p q : ℕ} (starts : M.Fixed p q) (V Y : Table n)
    (eq : M.reportFixed p q V = M.reportFixed p q Y) (a : Addr n) :
    M.run (diag a V) (len n) = M.run (diag a Y) (len n) := by
  let z := diag a V
  let y := diag a Y
  have aux (d t : ℕ) (clock : t+d = len n)
      (same : M.run z t = M.run y t)
      (enter : t = 0 ∨ M.address z (t-1) ∨ M.address z t) :
      M.run z (len n) = M.run y (len n) := by
    induction d using Nat.strong_induction_on generalizing t with
    | h d ih =>
      by_cases done : t = len n
      · exact done ▸ same
      by_cases test : M.address z t
      · refine ih (d-1) (by omega) (t+1) (by omega) (M.address_step V Y a t same test) ?_
        exact .inr (.inl test)
      have jumpEq : M.jump V t = M.jump Y t := by
        rcases starts z t (by omega) (by tauto) test with rfl | rfl
        · exact congrArg Prod.fst eq
        · exact congrArg Prod.snd eq
      let u := (M.jump V t (M.run z t)).1.val
      obtain ⟨lo,arrive,sv⟩ := M.jump_ok V a t (by omega)
      have sy := (M.jump_ok Y a t (by omega)).2.2
      rw [← jumpEq,← same] at sy
      have next : M.run z u = M.run y u := sv.trans sy.symm
      have event : u = len n ∨ M.address z u := arrive
      rcases event with fin | addr
      · exact fin ▸ next
      have later : t < u := lt_of_le_of_ne lo (by rintro e; rw [e] at test; contradiction)
      have endAt : u ≤ len n := Nat.le_of_lt_succ (Fin.isLt _)
      exact ih (len n-u) (by omega) u (by omega) next (.inr (.inr addr))
  exact aux (len n) 0 (by omega) rfl (.inl rfl)

#print axioms fixed_equal
end FullRead.Machine
