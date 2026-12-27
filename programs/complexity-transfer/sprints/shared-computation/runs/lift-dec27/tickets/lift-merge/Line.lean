import Charge

/-! Specialize the physical charge to n+1 real positions. A fall at i means
the i-th prefix ends in one (unless empty) and the next bit is zero
(unless at the right boundary). Outputs themselves give no addresses. -/

namespace MergeCharge.Line
open scoped Classical
noncomputable section

abbrev Row (n : ℕ) (M : Type) := Fin (n+1) → M
abbrev Table (n : ℕ) (M : Type) := Fin (n+1) → M → Bool
abbrev Edge (n : ℕ) (M : Type) := M ⊕ M ⊕ (Fin n × M × M)

variable {n : ℕ} {M J T : Type}

def pos : Edge n M → ℕ
  | .inl _ => 0
  | .inr (.inl _) => n+1
  | .inr (.inr (i,_,_)) => i.val+1

def inner : Edge n M → Prop
  | .inr (.inr _) => True
  | _ => False

def addr : Edge n M → Row n M
  | .inl x => fun _ => x
  | .inr (.inl x) => fun _ => x
  | .inr (.inr (i,x,y)) => fun j => if j.val = i.val then x else y

def side (i : ℕ) (j : Fin (n+1)) := j.val = i ∨ j.val+1 = i
def before (i : ℕ) (j : Fin (n+1)) := decide (j.val < i)

def fall (a : Row n M) (b : Table n M) (i : ℕ) :=
  i ≤ n+1 ∧ ∀ j, side i j → b j (a j) = before i j

def test (e : Edge n M) (a : Row n M) (b : Table n M) : Prop :=
  (∀ j, side (pos e) j → a j = addr e j) ∧
  (∀ j, b j (a j) = before (pos e) j) ∧
  (∀ j, side (pos e) j → ∀ u, b j u = before (pos e) j → u = addr e j)

theorem pos_le (e : Edge n M) : pos e ≤ n+1 := by
  rcases e with _ | _ | ⟨i,_,_⟩ <;> simp only [pos] <;> omega

theorem same {e f : Edge n M} (p : pos e = pos f)
    (h : ∀ j, side (pos e) j → addr e j = addr f j) : e = f := by
  rcases e with x | x | ⟨i,x,y⟩ <;> rcases f with u | u | ⟨k,u,v⟩ <;>
    simp only [pos] at p h <;> try omega
  · have eq := h ⟨0,by omega⟩ (Or.inl rfl)
    simp only [addr] at eq
    rw [eq]
  · have eq := h ⟨n,by omega⟩ (Or.inr rfl)
    simp only [addr] at eq
    rw [eq]
  · have ik : i = k := Fin.ext (by omega)
    subst k
    have eq := h i.castSucc (Or.inr rfl)
    have eq' := h i.succ (Or.inl rfl)
    simp [addr] at eq eq'
    rw [eq,eq']

/-- An interior edge has a real endpoint free of the other test, or a
required address on which the two patterns disagree. -/
theorem different {e f : Edge n M} (he : inner e) (ne : f ≠ e) :
    ∃ j, side (pos e) j ∧
      ((¬ side (pos f) j) ∨ (pos f = pos e ∧ addr f j ≠ addr e j)) := by
  by_cases eq : pos f = pos e
  · by_contra bad
    apply ne
    apply same eq
    intro j hj
    by_contra h
    exact bad ⟨j,eq ▸ hj,Or.inr ⟨eq,h⟩⟩
  rcases e with _ | _ | ⟨i,x,y⟩
  · exact False.elim he
  · exact False.elim he
  by_cases s : side (pos f) i.castSucc
  · refine ⟨i.succ,Or.inl rfl,Or.inl ?_⟩
    change i.val = pos f ∨ i.val+1 = pos f at s
    change pos f ≠ i.val+1 at eq
    change ¬ (i.val+1 = pos f ∨ i.val+1+1 = pos f)
    omega
  exact ⟨i.castSucc,Or.inr rfl,Or.inl s⟩

theorem only {a : Row n M} {b : Table n M} {e : Edge n M} {i : ℕ}
    (p : test e a b) (h : fall a b i) : i = pos e := by
  have bnd := pos_le e
  rcases h with ⟨hi,h⟩
  rcases Nat.lt_trichotomy i (pos e) with lt|eq|gt
  · let j : Fin (n+1) := ⟨i,by omega⟩
    have diff := (p.2.1 j).symm.trans (h j (Or.inl rfl))
    simp [before,j,lt] at diff
  · exact eq
  · let j : Fin (n+1) := ⟨i-1,by omega⟩
    have diff := (p.2.1 j).symm.trans (h j (Or.inr (by dsimp [j]; omega)))
    have h1 : ¬ j.val < pos e := by dsimp [j]; omega
    have h2 : j.val < i := by dsimp [j]; omega
    simp [before,h1,h2] at diff

/-- Outside the tested scope the other addresses can be colored to
avoid any second specified cut. -/
def makeRow (f : Edge n M) (u : M) : Row n M :=
  fun j => if side (pos f) j then addr f j else u

def makeTable (f : Edge n M) (u : M) (cut : ℕ) : Table n M :=
  fun j x => if x = makeRow f u j then before (pos f) j
    else if side (pos f) j then !before (pos f) j else !before cut j

theorem make (f : Edge n M) (u : M) (cut : ℕ) :
    test f (makeRow f u) (makeTable f u cut) := by
  refine ⟨fun j h => by simp [makeRow,h],fun j => by simp [makeTable],?_⟩
  intro j h x hx
  by_contra ne
  simp [makeTable,makeRow,h,ne] at hx

theorem exclude [Nontrivial M] {e f : Edge n M} (he : inner e) (ne : f ≠ e) :
    ∃ a b, test f a b ∧ ∃ j, side (pos e) j ∧
      a j ≠ addr e j ∧ b j (addr e j) ≠ before (pos e) j := by
  obtain ⟨j,hj,h⟩ := different he ne
  obtain ⟨u,hu⟩ := exists_ne (addr e j)
  refine ⟨_,_,make f u (pos e),j,hj,?_⟩
  rcases h with h|⟨eq,neq⟩
  · simp [makeRow,makeTable,h,hu,Ne.symm hu]
  · simp [makeRow,makeTable,eq,hj,neq,Ne.symm neq]

abbrev Protocol (n : ℕ) (M J T : Type) := Cover J T (Row n M) (Table n M)

variable {D : Protocol n M J T} {label : T → ℕ}

def Solves (D : Protocol n M J T) (label : T → ℕ) :=
  ∀ t a b, D.mem (.inr t) a b → fall a b (label t)

def Meets (D : Protocol n M J T) (t : T) (e : Edge n M) :=
  ∃ a b, test e a b ∧ D.mem (.inr t) a b

theorem fixes (ok : Solves D label) {t : T} {e : Edge n M} (me : Meets D t e) :
    label t = pos e ∧ ∀ a b, D.mem (.inr t) a b →
      ∀ j, side (pos e) j → a j = addr e j ∧ b j (addr e j) = before (pos e) j := by
  obtain ⟨x,y,p,h⟩ := me
  have eq := only p (ok t x y h)
  refine ⟨eq,?_⟩
  intro a b ab j hj
  have ay := ok t a y (D.cross _ _ _ _ _ ab h)
  have xb := ok t x b (D.cross _ _ _ _ _ h ab)
  rw [eq] at ay xb
  refine ⟨p.2.2 j hj _ (ay.2 j hj),?_⟩
  rw [← p.1 j hj]
  exact xb.2 j hj

theorem unique (ok : Solves D label) {t : T} {e f : Edge n M}
    (he : Meets D t e) (hf : Meets D t f) : e = f := by
  obtain ⟨ex,fx⟩ := fixes ok he
  obtain ⟨ey,fy⟩ := fixes ok hf
  have eq := ex.symm.trans ey
  obtain ⟨x,y,_,h⟩ := he
  exact same eq fun j hj =>
    (fx x y h j hj).1.symm.trans (fy x y h j (eq ▸ hj)).1

variable [Nontrivial M]

/-- Unused sinks can be assigned any tag. If this spoils uniqueness,
the fiber inequality pays for the additional sink. -/
def tag (D : Protocol n M J T) (t : T) : Edge n M :=
  if h : ∃ e, Meets D t e then Classical.choose h else .inl (Classical.arbitrary M)

def tests (ok : Solves D label) : D.Tests (Edge n M) where
  pair := test
  somePair := fun f => ⟨_,_,make f (Classical.arbitrary M) 0⟩
  tag := tag D
  designated := inner
  sound := by
    intro e a b t p h
    have hit : Meets D t e := ⟨a,b,p,h⟩
    have ex : ∃ f, Meets D t f := ⟨e,hit⟩
    rw [tag,dif_pos ex]
    exact unique ok (Classical.choose_spec ex) hit
  separate := by
    intro e f t ie ne me
    have keep := (fixes ok (t:=t) (e:=e) me).2
    obtain ⟨a,b,p,j,hj,na,nb⟩ := exclude ie ne
    exact ⟨a,b,p,fun y h => na (keep a y h j hj).1,
      fun x h => nb (keep x b h j hj).2⟩

variable [Fintype M]

omit [Nontrivial M] in
theorem tags :
    Fintype.card (Edge n M) = 2*Fintype.card M + n*(Fintype.card M*Fintype.card M) := by
  simp only [Edge,Fintype.card_sum,Fintype.card_prod,Fintype.card_fin]
  omega

theorem interior (ok : Solves D label) :
    Cover.count (tests ok) = n*(Fintype.card M*Fintype.card M) := by
  unfold Cover.count
  rw [Finset.card_filter,Fintype.sum_sum_type,Fintype.sum_sum_type]
  simp [tests,inner,Fintype.card_prod]

variable [Fintype J] [Fintype T]

theorem lower (ok : Solves D label) :
    let N := n*(Fintype.card M*Fintype.card M)
    let L := 2*Fintype.card M + N
    L ≤ Fintype.card T ∧
    N + 3*L ≤ 2*Fintype.card J + Fintype.card T + 2 ∧
    4*L + N ≤ 2*(Fintype.card (J ⊕ T) + 1) := by
  have h := Cover.bound (tests ok)
  rw [tags,interior] at h
  exact h

theorem binary (ok : Solves D label) (two : Fintype.card M = 2) :
    10*(n+1) ≤ Fintype.card (J ⊕ T) + 3 ∧
    (10*(n+1) = Fintype.card (J ⊕ T) + 3 → Fintype.card T = 4*(n+1)) := by
  apply Cover.twoAddresses (tests ok) (n+1) (by omega)
  · rw [tags,two]; omega
  · rw [interior,two]; omega

#print axioms MergeCharge.Line.lower
#print axioms MergeCharge.Line.binary

end
end MergeCharge.Line
