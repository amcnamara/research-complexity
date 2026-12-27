import Std

/-! Local parts of the range-reduction argument. The premises of Essential
and Local are explicit. All target outputs are interpreted by a fixed map. -/

namespace LocalIndex

variable {I A V R C L J : Type}

def read (x : I → A) (y : I → A → Bool) : I → Bool := fun i => y i (x i)

/-- For any coordinate there is a context in which changing just that
coordinate gives disjoint answer sets. -/
def Essential (S : (I → Bool) → V → Prop) : Prop :=
  ∀ e : I, ∃ z : I → Bool, ∀ u v : I → Bool,
    (∀ i, i ≠ e → u i = z i) → (∀ i, i ≠ e → v i = z i) →
    u e ≠ v e → ∀ a, S u a → S v a → False

structure Local (I A V R C L : Type) (S : (I → Bool) → V → Prop) where
  row : (I → A) → R
  col : (I → A → Bool) → C
  legal : R → C → L → Prop
  decode : L → V
  total : ∀ r c, ∃ l, legal r c l
  sound : ∀ x y l, legal (row x) (col y) l → S (read x y) (decode l)

variable {S : (I → Bool) → V → Prop}

theorem common (P : Local I A V R C L S) {x x' : I → A} {y y' : I → A → Bool}
    (xr : P.row x = P.row x') (yc : P.col y = P.col y') :
    ∃ a, S (read x y) a ∧ S (read x' y') a := by
  obtain ⟨l, hl⟩ := P.total (P.row x) (P.col y)
  exact ⟨_, P.sound x y l hl, P.sound x' y' l (by rw [← xr, ← yc]; exact hl)⟩

theorem rows (h : Essential S) (P : Local I A V R C L S) : ∀ ⦃x x'⦄, P.row x = P.row x' → x = x' := by
  classical
  intro x x' eq
  funext e
  apply Classical.byContradiction
  intro ne
  obtain ⟨z, hz⟩ := h e
  let y : I → A → Bool := fun i a =>
    if i = e then decide (a = x e) else z i
  obtain ⟨a, l, r⟩ := common P (y := y) eq rfl
  exact hz (read x y) (read x' y) (by intro i hi; simp [read, y, hi])
    (by intro i hi; simp [read, y, hi]) (by simp [read, y, Ne.symm ne]) a l r

/-- Two reserved cells, with all remaining cells independent. -/
def fill (t : I → J → Bool) (i : I) : Bool ⊕ J → Bool
  | .inl b => b
  | .inr j => t i j

theorem columns (h : Essential S) (P : Local I (Bool ⊕ J) V R C L S) :
    ∀ ⦃t t'⦄, P.col (fill t) = P.col (fill t') → t = t' := by
  classical
  intro t t' eq
  funext e j
  apply Classical.byContradiction
  intro ne
  obtain ⟨z, hz⟩ := h e
  let x : I → Bool ⊕ J := fun i => if i = e then .inr j else .inl (z i)
  obtain ⟨a, l, r⟩ := common P (x := x) (y := fill t) (y' := fill t') rfl eq
  exact hz (read x (fill t)) (read x (fill t'))
    (by intro i hi; simp [read, x, hi, fill]) (by intro i hi; simp [read, x, hi, fill])
    (by simpa [read, x, fill] using ne) a l r

/-- With all non-axis tables fixed, a set of wrong parities determines
the bits at every projected position on the remaining axis. -/
def wrong (T : A → A → A → Prop) (c : Bool) (u v w : A → Bool) : Prop :=
  ∀ i j k, T i j k → ((u i ^^ v j) ^^ w k) ≠ c

theorem determined {T : A → A → A → Prop} {c : Bool} {u u' v w : A → Bool}
    (h : wrong T c u v w) (h' : wrong T c u' v w)
    (agree : ∀ i, (¬ ∃ j k, T i j k) → u i = u' i) : u = u' := by
  funext i
  by_cases hi : ∃ j k, T i j k
  · obtain ⟨j, k, ok⟩ := hi
    have a := h i j k ok
    have b := h' i j k ok
    exact (by decide : ∀ a b d f g : Bool,
      ((a ^^ d) ^^ f) ≠ g → ((b ^^ d) ^^ f) ≠ g → a = b) _ _ _ _ _ a b
  · exact agree i hi

section Switch

variable [DecidableEq A]

def swap (first chosen s : A) : A :=
  if s = first then chosen else if s = chosen then first else s

def slotRow (a : A × J) (j : A) : Option J := if j = a.1 then some a.2 else none

def slotCol (b : A × J → Bool) (j : A) : Option J → Bool
  | none => false
  | some i => b (j, i)

theorem switched (first s : A) (a : A × J) (b : A × J → Bool) :
    read (slotRow a) (slotCol b) (swap first a.1 s) =
      if s = first then b a else false := by
  by_cases h : s = first
  · simp [read, swap, slotRow, slotCol, h]
  by_cases g : s = a.1
  · have ne : first ≠ a.1 := by intro he; exact h (g.trans he.symm)
    simp [read, swap, slotRow, slotCol, h, g, ne, Ne.symm ne]
  · simp [read, swap, slotRow, slotCol, h, g]

end Switch

#print axioms rows
#print axioms columns
#print axioms determined
#print axioms switched

end LocalIndex
