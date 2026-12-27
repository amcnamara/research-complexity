import Std

/- A full-product cover DAG from a DAG that only handles one fixed
   reverse difference. The new vertex type is one root plus two copies.
   No search algorithm, cut estimate or size lower bound is assumed. -/

namespace ReversePort

variable {I M K V : Type}

def selected (a : I → M) (b : I → M → Bool) (j : I) := b j (a j)

/-- The step may reuse children from any other parent. -/
structure Cover (V : Type) (R : (I → Bool) → K → Prop)
    (X : (I → M) → Prop) (Y : (I → M → Bool) → Prop) where
  A : V → (I → M) → Prop
  B : V → (I → M → Bool) → Prop
  root : V
  rootA : ∀ a, X a → A root a
  rootB : ∀ b, Y b → B root b
  rank : V → Nat
  step : ∀ v, (∃ k, ∀ a b, A v a → B v b → R (selected a b) k) ∨
    ∃ u w, rank u < rank v ∧ rank w < rank v ∧
      ∀ a b, A v a → B v b → (A u a ∧ B u b) ∨ (A w a ∧ B w b)

variable [DecidableEq I] [DecidableEq M]
variable (S : I → Prop) (t : I → M) (s : I → Bool) (i : I) (w : M)

/-- S is the variable set, t the port tuple and s the falsifying word.
    Outside S the entries of t and s are irrelevant. -/
def revRow (a : I → M) : Prop := ¬∀ j, S j → a j = t j

def revCol (b : I → M → Bool) : Prop := ¬∀ j, S j → b j (t j) = s j

def side (a : I → M) := decide (a i = t i)

def rowMap (e : Bool) (a : I → M) (j : I) :=
  if j = i ∧ e = true then w else a j

def colMap (e : Bool) (b : I → M → Bool) (j : I) (u : M) :=
  if j = i then
    if u = t i then !(s i) else if e then b i (t i) else b i u
  else b j u

theorem row_hit (hi : S i) (hw : w ≠ t i)
    {e : Bool} {a : I → M} (he : side t i a = e) :
    revRow S t (rowMap i w e a) := by
  subst e
  intro h
  specialize h i hi
  by_cases ha : a i = t i <;> simp [rowMap, side, ha, hw] at h

theorem col_hit (hi : S i) (e : Bool) (b : I → M → Bool) :
    revCol S t s (colMap t s i e b) := by
  intro h
  specialize h i hi
  simp [colMap] at h

theorem word_preserved (hw : w ≠ t i) (e : Bool)
    (a : I → M) (b : I → M → Bool) (he : side t i a = e) :
    selected (rowMap i w e a) (colMap t s i e b) = selected a b := by
  subst e
  funext j
  by_cases hj : j = i
  · subst j
    by_cases ha : a i = t i <;> simp [selected, rowMap, colMap, side, ha, hw]
  · simp [selected, rowMap, colMap, hj]

/-- For finite V of size h this gives 1 + 2h nodes. The step alternatives
    are local cover or whole-rectangle answer, with arbitrary sibling
    overlap allowed. Node sets outside the root promise may be unrestricted.
    Intersect them with the root promise first for exact rooted rectangles. -/
def full (R : (I → Bool) → K → Prop) (hi : S i) (hw : w ≠ t i)
    (D : Cover V R (revRow S t) (revCol S t s)) :
    Cover (Option (Bool × V)) R (fun _ : I → M => True) (fun _ => True) where
  A v a := match v with
    | none => True
    | some (e, u) => side t i a = e ∧ D.A u (rowMap i w e a)
  B v b := match v with
    | none => True
    | some (e, u) => D.B u (colMap t s i e b)
  root := none
  rootA _ _ := trivial
  rootB _ _ := trivial
  rank v := match v with
    | none => D.rank D.root + 1
    | some (_, u) => D.rank u
  step := by
    intro v
    cases v with
    | none =>
      refine .inr ⟨some (false,D.root), some (true,D.root),
        Nat.lt_succ_self _, Nat.lt_succ_self _, ?_⟩
      intro a b _ _
      have go (e : Bool) (he : side t i a = e) :
          (side t i a = e ∧ D.A D.root (rowMap i w e a)) ∧
          D.B D.root (colMap t s i e b) :=
        ⟨⟨he, D.rootA _ (row_hit S t i w hi hw he)⟩, D.rootB _ (col_hit S t s i hi e b)⟩
      rcases Bool.eq_false_or_eq_true (side t i a) with he | he
      · exact .inr (go true he)
      · exact .inl (go false he)
    | some p =>
      obtain ⟨e,u⟩ := p
      rcases D.step u with ⟨k,h⟩ | ⟨v,z,hv,hz,h⟩
      · refine .inl ⟨k, ?_⟩
        intro a b ha hb
        obtain ⟨he, hx⟩ := ha
        rw [← word_preserved t s i w hw e a b he]
        exact h _ _ hx hb
      · refine .inr ⟨some (e,v), some (e,z), hv, hz, ?_⟩
        intro a b ha hb
        obtain ⟨he, hx⟩ := ha
        exact (h _ _ hx hb).elim
          (fun p => .inl ⟨⟨he,p.1⟩,p.2⟩)
          (fun p => .inr ⟨⟨he,p.1⟩,p.2⟩)

#print axioms row_hit
#print axioms col_hit
#print axioms word_preserved
#print axioms full

end ReversePort
