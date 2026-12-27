import Std

/-! The cell type may include arbitrary tape fields and transition indices.
The two projections have erased their traversal sides and automaton states. -/
namespace RowCheck
variable {α : Type} {last : α → Prop}

inductive Full (last : α → Prop) : List α → Prop
  | final {c} : last c → Full last [c]
  | more {c cs} : ¬ last c → Full last cs → Full last (c :: cs)

/-- In a concatenation the first right flag forces the split. -/
theorem cut {a b s t : List α} (ha : Full last a) (hb : Full last b)
    (eq : a ++ s = b ++ t) : a = b ∧ s = t := by
  induction ha generalizing b with
  | @final c hc =>
    cases hb with
    | final hd =>
      simp only [List.cons_append, List.nil_append, List.cons.injEq] at eq
      exact ⟨by rw [eq.1], eq.2⟩
    | more hd _ =>
      have h := (List.cons.inj eq).1
      exact False.elim (hd (h ▸ hc))
  | @more c cs hc _ ih =>
    cases hb with
    | final hd =>
      have h := (List.cons.inj eq).1
      exact False.elim (hc (h.symm ▸ hd))
    | more hd rest =>
      obtain ⟨h, tail⟩ := List.cons.inj eq
      obtain ⟨same, rem⟩ := ih rest tail
      exact ⟨by rw [same, h], rem⟩

abbrev Group (α : Type) := List α × List α

/-- Each group stores the old row and the new row, in that order. -/
inductive Linked (step : List α → List α → Prop) :
    List α → List (Group α) → List α → Prop
  | done {a} : Linked step a [] a
  | next {a b gs z} : step a b → Linked step b gs z → Linked step a ((a,b)::gs) z

/-- Equality of the two flat strings forces each old row to be exactly the
previous new row. This includes the stop row and the empty list of groups. -/
theorem synchronize {a z : List α} {gs : List (Group α)} {step : List α → List α → Prop}
    (top : Full last a)
    (groups : ∀ g ∈ gs, Full last g.1 ∧ Full last g.2 ∧ step g.1 g.2)
    (same : a ++ (gs.map Prod.snd).flatten = (gs.map Prod.fst).flatten ++ z) :
    Linked step a gs z := by
  induction gs generalizing a with
  | nil =>
    simp at same
    subst a
    exact .done
  | cons g gs ih =>
    obtain ⟨x,y⟩ := g
    obtain ⟨hx,hy,hstep⟩ := groups (x,y) (by simp)
    simp only [List.map_cons, List.flatten_cons, List.append_assoc] at same
    obtain ⟨e, rest⟩ := cut top hx same
    change a = x at e
    subst a
    exact .next hstep (ih hy (fun p hp => groups p (List.mem_cons_of_mem _ hp)) rest)

/-- Once the actual rows are fixed there is only one list of groups. -/
theorem unique {a z : List α} {gs gs' : List (Group α)} {step : List α → List α → Prop}
    (p : Linked step a gs z) (q : Linked step a gs' z)
    (same : gs.map Prod.snd = gs'.map Prod.snd) : gs = gs' := by
  induction p generalizing gs' with
  | done => cases q <;> simp_all
  | next _ _ ih =>
    cases q with
    | done => simp at same
    | next _ rest =>
      obtain ⟨e,tail⟩ := List.cons.inj same
      simp only at e
      subst_vars
      rw [ih rest tail]

/-- West cannot disappear before the final row. Arbitrary initial offsets
and a right boundary are allowed. The east marker gives the other half. -/
theorem width (t origin right : Nat) (w e : Nat → Nat)
    (start : w 0 = origin ∧ e 0 = origin)
    (step : ∀ i < t, w i = w (i+1) + 1 ∧ e (i+1) = e i + 1)
    (stop : w t = 0 ∧ e t = right) :
    origin = t ∧ right + 1 = 2*t + 1 := by
  have pos (i : Nat) (hi : i ≤ t) : w i + i = origin ∧ e i = origin + i := by
    induction i with
    | zero => simpa using start
    | succ i ih =>
      have := ih (by omega)
      have := step i (by omega)
      omega
  have := pos t (Nat.le_refl t)
  omega

#print axioms synchronize
#print axioms unique
#print axioms width
end RowCheck
