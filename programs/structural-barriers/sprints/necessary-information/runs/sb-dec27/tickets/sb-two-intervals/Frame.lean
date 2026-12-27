import Jump

/-!
A frame stores one bit per gate of a short window and a jump map
at its common end. The second frame is indexed by the first cut's
label, even if two exits differ in their absolute layer numbers.
-/

namespace FullRead
abbrev Frame (n : ℕ) (S : Type) := (Fin (2*n+1) → S → Bool) × Jump n S
abbrev Two (n : ℕ) (S : Type) := Frame n S × (S → Frame n S)

namespace Machine
variable {n : ℕ} {S : Type} (M : Machine n S)

def frame (V : Table n) (t : ℕ) : Frame n S :=
  (fun d s => Sum.elim (fun _ => false) V (M.wire (t+d.val) s),
    M.jump V (cut n t))

def reportTwo (V : Table n) : Two n S :=
  let f := M.frame V 0
  (f, fun s => M.frame V (f.2 s).1.val)

theorem agree_window (V Y : Table n) (a : Addr n) {t : ℕ} (le : t ≤ len n)
    (frameEq : M.frame V t = M.frame Y t)
    (same : M.run (diag a V) t = M.run (diag a Y) t) :
    M.run (diag a V) (cut n t) = M.run (diag a Y) (cut n t) := by
  have aux (u : ℕ) (lo : t ≤ u) (hi : u ≤ cut n t) :
      M.run (diag a V) u = M.run (diag a Y) u := by
    induction u,lo using Nat.le_induction with
    | base => exact same
    | succ u lo ih =>
      have pre := ih (by omega)
      have di : u-t < 2*n+1 := by unfold cut at hi; omega
      let d : Fin (2*n+1) := ⟨u-t,di⟩
      have e := congrFun (congrFun (congrArg Prod.fst frameEq) d) (M.run (diag a V) u)
      simp only [frame,d,Nat.add_sub_of_le lo] at e
      rw [run,run,← pre]
      cases gate : M.wire u (M.run (diag a V) u) with
      | inl j => rfl
      | inr j =>
        simp only [gate,Sum.elim_inr] at e
        simp only [diag,Sum.elim_inr,e]
  exact aux _ (by unfold cut; omega) le_rfl

theorem at_exit (V : Table n) (a : Addr n) (t : ℕ) :
    let z := diag a V
    let y := (M.frame V t).2 (M.run z (cut n t))
    M.Exit z t y.1.val ∧ M.run z y.1.val = y.2 := by
  have h := M.jump_ok V a (cut n t) (min_le_left _ _)
  exact ⟨⟨h.1,Nat.le_of_lt_succ (Fin.isLt _),h.2.1⟩,h.2.2⟩

theorem agree_exit (V Y : Table n) (a : Addr n) {t : ℕ} (le : t ≤ len n)
    (frameEq : M.frame V t = M.frame Y t)
    (same : M.run (diag a V) t = M.run (diag a Y) t) :
    let u := ((M.frame V t).2 (M.run (diag a V) (cut n t))).1.val
    M.Exit (diag a V) t u ∧ M.run (diag a V) u = M.run (diag a Y) u := by
  obtain ⟨exit,atV⟩ := M.at_exit V a t
  have atY := (M.at_exit Y a t).2
  have live := M.agree_window V Y a le frameEq same
  rw [← frameEq,← live] at atY
  exact ⟨exit,atV.trans atY.symm⟩

/-- One report determines the complete vector of predictions for
each seed, including any errors. -/
theorem two_equal (fresh : M.Fresh) (cap : M.Capped 2) (V Y : Table n)
    (eq : M.reportTwo V = M.reportTwo Y) (a : Addr n) :
    M.run (diag a V) (len n) = M.run (diag a Y) (len n) := by
  have head : M.frame V 0 = M.frame Y 0 := congrArg Prod.fst eq
  let s := M.run (diag a V) (cut n 0)
  let t := ((M.frame V 0).2 s).1.val
  have next : M.frame V t = M.frame Y t := by
    have e := congrFun (congrArg Prod.snd eq) s
    simp only [reportTwo,← head] at e
    exact e
  obtain ⟨first,same⟩ := M.agree_exit V Y a (Nat.zero_le _) head rfl
  obtain ⟨second,last⟩ := M.agree_exit V Y a first.2.1 next same
  exact M.address_tail V Y a second.2.1 last
    (fun _ lo hi => M.past_two fresh cap _ first second lo hi)

#print axioms two_equal
end Machine
end FullRead
