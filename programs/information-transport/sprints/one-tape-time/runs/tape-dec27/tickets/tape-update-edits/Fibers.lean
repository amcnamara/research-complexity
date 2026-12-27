import Std

namespace EditFibers

def checkBit (a u v : Bool) := (a ^^ u) ^^ v

/-- With the prepared word, parity word and bits outside one interval
    of length at most m fixed, both data words are fixed. -/
theorem recover {m start h : Nat} (short : h ≤ m)
    (a u v u' v' : Nat → Bool)
    (first : ∀ j < m, (j < start ∨ start + h ≤ j) → u j = u' j)
    (second : ∀ j < m, (m+j < start ∨ start + h ≤ m+j) → v j = v' j)
    (same : ∀ j < m, checkBit (a j) (u j) (v j) = checkBit (a j) (u' j) (v' j)) :
    ∀ j < m, u j = u' j ∧ v j = v' j := by
  intro j hj
  have one : u j = u' j ∨ v j = v' j := by
    by_cases hidden : start ≤ j ∧ j < start+h
    · exact .inr (second j hj (by omega))
    exact .inl (first j hj (by omega))
  have eq := same j hj
  revert one eq
  cases a j <;> cases u j <;> cases v j <;> cases u' j <;> cases v' j <;> decide

variable {A B : Type} {n d b : Nat}

private theorem viaList (f : Fin n → A) (ys : List A)
    (inj : ∀ i j, f i = f j → i = j) (mem : ∀ i, f i ∈ ys) :
    n ≤ ys.length := by
  classical
  induction n generalizing ys with
  | zero => exact Nat.zero_le _
  | succ n ih =>
    let a := f (Fin.last n)
    have hit : a ∈ ys := mem _
    have keep (j : Fin n) : f j.castSucc ∈ ys.erase a := by
      have ne : f j.castSucc ≠ a := by
        intro equal
        have eq := congrArg Fin.val (inj j.castSucc (Fin.last n) equal)
        exact Nat.ne_of_lt j.isLt eq
      exact (List.mem_erase_of_ne ne).mpr (mem _)
    have low := ih (fun j => f j.castSucc) (ys.erase a)
      (fun i j h => Fin.ext (congrArg (fun x : Fin (n+1) => x.val) (inj _ _ h))) keep
    rw [List.length_erase_of_mem hit] at low
    have pos := List.length_pos_of_mem hit
    omega

private def split (n d : Nat) (i : Fin (n*d)) : Fin n × Fin d :=
  have u : i.val < d*n := by rw [Nat.mul_comm d n]; exact i.isLt
  have pos : 0 < d := by
    by_cases hd : d = 0
    · simp [hd] at u
    omega
  (⟨i.val / d, Nat.div_lt_of_lt_mul u⟩, ⟨i.val % d,Nat.mod_lt _ pos⟩)

private theorem splitInj (i j : Fin (n*d)) (eq : split n d i = split n d j) : i = j := by
  have q : i.val / d = j.val / d := congrArg (fun x => x.1.val) eq
  have r : i.val % d = j.val % d := congrArg (fun x => x.2.val) eq
  apply Fin.ext
  have e := Nat.div_add_mod i.val d
  rw [q,r,Nat.div_add_mod] at e
  exact e.symm

/-- Heavy histories each have d distinct donors in the same full
    residual class. Each donor has b sampled endings, disjoint across
    the donors for that history. Count in the full YES list. -/
theorem heavy (yes : List (A × B)) (hist : Fin n → A) (donor : Fin n → Fin d → A)
    (tail : A → Fin b → B) (samePast : A → A → Prop)
    (unique : ∀ i j, hist i = hist j → i = j)
    (distinct : ∀ i j k, donor i j = donor i k → j = k)
    (common : ∀ i j k, samePast (donor i j) (donor i k))
    (separate : ∀ x y r s, samePast x y → tail x r = tail y s → x = y ∧ r = s)
    (accept : ∀ i j t, (hist i, tail (donor i j) t) ∈ yes) :
    n*d*b ≤ yes.length := by
  let enc := fun z : Fin (n*d*b) =>
    let ix := split (n*d) b z
    let p := split n d ix.1
    (hist p.1, tail (donor p.1 p.2) ix.2)
  apply viaList enc yes _ (fun _ => accept _ _ _)
  intro u v eq
  apply splitInj
  unfold enc at eq
  generalize split (n*d) b u = left at *
  generalize split (n*d) b v = right at *
  obtain ⟨x,r⟩ := left
  obtain ⟨y,s⟩ := right
  have pair : ∀ i j i' j',
      (hist i, tail (donor i j) r) = (hist i', tail (donor i' j') s) →
      (i,j) = (i',j') ∧ r = s := by
    intro i j i' j' h
    obtain ⟨e,t⟩ := Prod.mk.inj h
    have := unique i i' e
    subst i'
    obtain ⟨xd,rs⟩ := separate _ _ _ _ (common i j j') t
    exact ⟨by rw [distinct i j j' xd],rs⟩
  obtain ⟨ij,rs⟩ := pair (split n d x).1 (split n d x).2
    (split n d y).1 (split n d y).2 eq
  rw [splitInj x y ij, rs]

private theorem block (a a' j j' d : Nat) (lt : a < a') (pos : j < d) :
    a*d+j < a'*d+j' := by
  have := Nat.mul_le_mul_right d (show a+1 ≤ a' by omega)
  rw [Nat.succ_mul] at this
  omega

/-- For a light cheap history, encode its common past and end
    configuration jointly, then its rank in that residual class. -/
theorem light {c : Nat} (group : Fin n → Fin c) (rank : Fin n → Fin d)
    (different : ∀ i j, group i = group j → rank i = rank j → i = j) :
    n ≤ c*d := by
  let enc := fun i => (group i).val*d + (rank i).val
  have h (i : Fin n) : enc i ∈ List.range (c*d) := by
    apply List.mem_range.mpr
    exact block _ c _ 0 _ (group i).isLt (rank i).isLt
  suffices u : n ≤ (List.range (c*d)).length by simpa using u
  apply viaList enc _ _ h
  intro i j eq
  unfold enc at eq
  have same : (group i).val = (group j).val := by
    by_cases lt : (group i).val < (group j).val
    · exact False.elim ((Nat.ne_of_lt (block _ _ _ _ _ lt (rank i).isLt)) eq)
    by_cases gt : (group j).val < (group i).val
    · exact False.elim ((Nat.ne_of_lt (block _ _ _ _ _ gt (rank j).isLt)) eq.symm)
    omega
  rw [same] at eq
  exact different i j (Fin.ext same) (Fin.ext (Nat.add_left_cancel eq))

#print axioms recover
#print axioms heavy
#print axioms light

end EditFibers
