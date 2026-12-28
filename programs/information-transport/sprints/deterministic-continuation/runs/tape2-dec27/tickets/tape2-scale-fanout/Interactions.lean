import Cover

/-! Two obstructions to treating an address as a subcube constraint.
    All proofs here come from actual pin masks, with a common raw input. -/

namespace TerminalCover.Interactions

variable {I K : Type} {x : I → Bool} {r m n k : K → Bool} {t : Expr I K}
         {b : Bool} {L L' : List I} {V V' : List (K × Expr I K)}
         {F : K → Prop}

def seen (V : List (K × Expr I K)) (e : K) := ∃ g, (e,g) ∈ V

theorem difference (p : Proof x k (exactPins m) t b L V)
    (changed : val x n k t ≠ b) :
    ∃ e, seen V e ∧ m e ≠ n e := by
  apply Classical.byContradiction
  intro none
  apply changed
  apply replay p x _ (fun _ _ => rfl)
  intro e g mem
  left
  apply Classical.byContradiction
  exact fun ne => none ⟨e,⟨g,mem⟩,ne⟩

/-- Opposite proofs must conflict on a pin. Otherwise they would both
    replay under a mask taking the first proof's decisions where seen. -/
theorem common (p : Proof x k (exactPins m) t true L V)
    (q : Proof x k (exactPins n) t false L' V') :
    ∃ e, seen V e ∧ seen V' e ∧ m e ≠ n e := by
  classical
  apply Classical.byContradiction
  intro none
  let o (e : K) := if seen V e then m e else n e
  have pos : val x o k t = true := by
    apply replay p x o (fun _ _ => rfl)
    intro e g mem
    left
    simp [o,show seen V e from ⟨g,mem⟩]
  have neg : val x o k t = false := by
    apply replay q x o (fun _ _ => rfl)
    intro e g mem
    left
    by_cases h : seen V e
    · have eq : m e = n e := by
        apply Classical.byContradiction
        exact fun ne => none ⟨e,h,⟨g,mem⟩,ne⟩
      simp [o,h,eq]
    · simp [o,h]
  simp [pos] at neg

/-- m is illegal at this address, n is legal and adjacent, r is legal
    while agreeing with m at the copied pin. -/
theorem exchange (p : Proof x k (exactPins m) t true L V)
    (a : val x n k t = false) (d : val x r k t = false)
    {e : K} (adj : ∀ i, m i ≠ n i → i = e) (copied : m e = r e) :
    seen V e ∧ ∃ f, f ≠ e ∧ seen V f ∧ m f ≠ r f := by
  obtain ⟨i,hi,di⟩ := difference p (n := n) (by simp [a])
  obtain ⟨j,hj,dj⟩ := difference p (n := r) (by simp [d])
  refine ⟨(adj i di) ▸ hi,j,?_,hj,dj⟩
  rintro rfl
  exact dj copied

def allowed (F : K → Prop) (r m : K → Bool) := ∀ i, ¬ F i → m i = r i

def cube (D : (K → Bool) → Prop) :=
  ∀ m : K → Bool, (∀ i, ∃ n, D n ∧ m i = n i) → D m

def fiber (F : K → Prop) (r : K → Bool) (x : I → Bool) (k : K → Bool)
    (t : Expr I K) (b : Bool) (m : K → Bool) := allowed F r m ∧ val x m k t = b

theorem omitted (miss : ¬ cube (fiber F r x k t b)) :
    ∃ m, allowed F r m ∧ val x m k t = (!b) ∧
      ∀ i, ∃ n, fiber F r x k t b n ∧ m i = n i := by
  apply Classical.byContradiction
  intro absent
  apply miss
  intro m coords
  have ok : allowed F r m := by
    intro i fixed
    obtain ⟨n,⟨hn,_⟩,eq⟩ := coords i
    exact eq.trans (hn i fixed)
  refine ⟨ok,?_⟩
  by_cases h : val x m k t = b
  · exact h
  have flip : val x m k t = (!b) := by
    cases d : val x m k t <;> cases b <;> simp_all
  exact (absent ⟨m,ok,flip,coords⟩).elim

theorem second (ok : allowed F r m)
    (p : Proof x k (exactPins m) t b L V)
    {e : K} (agree : ∃ o, fiber F r x k t (!b) o ∧ m e = o e) :
    ∃ j, F j ∧ seen V j ∧ j ≠ e := by
  obtain ⟨o,⟨fixed,eq⟩,same⟩ := agree
  obtain ⟨j,hit,diff⟩ := difference p (n := o) (by simp [eq])
  refine ⟨j,?_,hit,?_⟩
  · apply Classical.byContradiction
    intro hj
    exact diff ((ok j hj).trans (fixed j hj).symm)
  · rintro rfl
    exact diff same

/-- On a product of decisions, if neither row fiber is a subcube there
    are opposite actual proofs involving a common free pin and at least
    one more free pin each. The latter two pins may coincide. -/
theorem twoSided (neg : ¬ cube (fiber F r x k t false))
    (pos : ¬ cube (fiber F r x k t true)) :
    ∃ m n L V L' V' e,
      allowed F r m ∧ allowed F r n ∧
      Proof x k (exactPins m) t true L V ∧ Proof x k (exactPins n) t false L' V' ∧
      F e ∧ seen V e ∧ seen V' e ∧ m e ≠ n e ∧
      (∃ i, F i ∧ seen V i ∧ i ≠ e) ∧ (∃ j, F j ∧ seen V' j ∧ j ≠ e) := by
  obtain ⟨m,ok,yes,along⟩ := omitted neg
  obtain ⟨n,good,no,back⟩ := omitted pos
  obtain ⟨ls,vs,p⟩ := witness t x m k
  obtain ⟨ts,ws,q⟩ := witness t x n k
  rw [yes] at p
  rw [no] at q
  obtain ⟨e,hit,hit',diff⟩ := common p q
  have live : F e := by
    apply Classical.byContradiction
    intro fixed
    exact diff ((ok e fixed).trans (good e fixed).symm)
  exact ⟨m,n,ls,vs,ts,ws,e,ok,good,p,q,live,hit,hit',diff,
    second ok p (along e),second good q (back e)⟩

#print axioms TerminalCover.Interactions.common
#print axioms TerminalCover.Interactions.exchange
#print axioms TerminalCover.Interactions.omitted
#print axioms TerminalCover.Interactions.twoSided
end TerminalCover.Interactions
