import Std

/- Full-cube semantics for NNF conditioning. Supports can be arbitrary valid
   upper bounds. The finite application takes all the essential positions. -/
namespace SmallOverlap

abbrev Word (I : Type) := I → Bool
abbrev Fn (I : Type) := Word I → Prop
abbrev Pin (I : Type) := I → Option Bool
abbrev Sites (I : Type) := I → Prop

variable {I : Type}
def supports (f : Fn I) (U : Sites I) :=
  ∀ x y, (∀ i, U i → x i = y i) → (f x ↔ f y)

def essential (f : Fn I) (i : I) :=
  ∃ x y, (∀ j, j ≠ i → x j = y j) ∧ ¬ (f x ↔ f y)

def fill (a : Pin I) (x : Word I) : Word I := fun i => (a i).getD (x i)
def residual (f : Fn I) (a : Pin I) : Fn I := fun x => f (fill a x)
def loc (a : Pin I) (U : Sites I) [DecidablePred U] : Pin I :=
  fun i => if U i then a i else none

theorem forget {f : Fn I} {U : Sites I} [DecidablePred U] (s : supports f U)
    (a : Pin I) : residual f (loc a U) = residual f a := by
  funext x
  exact propext (s _ _ (fun i hi => by simp [fill, loc, hi]))

theorem survives {f : Fn I} {a : Pin I} {i : I}
    (h : essential (residual f a) i) : a i = none ∧ essential f i := by
  obtain ⟨x, y, eq, diff⟩ := h
  have same (j : I) (ne : j ≠ i) : fill a x j = fill a y j := by
    simp [fill, eq j ne]
  refine ⟨?_, fill a x, fill a y, same, diff⟩
  cases ha : a i with
  | none => rfl
  | some b =>
    have all : fill a x = fill a y := by
      funext j
      by_cases ne : j ≠ i
      · exact same j ne
      · have e : j = i := Classical.byContradiction ne
        simp [fill, e, ha]
    exact False.elim (diff (by unfold residual; rw [all]))

def overlap (f g : Fn I) : Sites I := fun i => essential f i ∧ essential g i

theorem localStep {f g : Fn I} {a : Pin I} {i : I}
    (h : overlap (residual f a) (residual g a) i) :
    a i = none ∧ overlap f g i :=
  ⟨(survives h.1).1, (survives h.1).2, (survives h.2).2⟩

def lit (i : I) (b : Bool) : Fn I := fun x => x i = b

theorem literalOnly {i j : I} {b : Bool}
    (h : essential (lit i b) j) : i = j := by
  obtain ⟨x, y, e, d⟩ := h
  apply Classical.byContradiction
  intro ne
  exact d (by unfold lit; rw [e i ne])

theorem prefixRule (f : Fn I) (i j : I) (x : Word I) :
    (f x ∧ (lit i false x ∨ lit j false x)) ↔
    ((f x ∧ lit i false x) ∨ (f x ∧ lit j false x)) := by
  exact and_or_left

variable [DecidableEq I]
def add (a : Pin I) (i : I) (b : Bool) : Pin I :=
  fun j => if j = i then some b else a j

theorem branchDisjoint (f : Fn I) (a : Pin I) (i j : I) (b : Bool) :
    ¬ overlap (lit i b) (residual f (add a i b)) j := by
  intro h
  have eq := literalOnly h.1
  have z := (survives h.2).1
  simp [add, eq] at z

theorem branchValue (f : Fn I) (a : Pin I) {x : Word I} {i : I} {b : Bool}
    (free : a i = none) (h : lit i b x) :
    residual f (add a i b) x ↔ residual f a x := by
  have eq : fill (add a i b) x = fill a x := by
    funext j
    by_cases ne : j = i
    · subst j
      unfold lit at h
      simp [add, fill, free, h]
    · simp [add, fill, ne]
  unfold residual
  rw [eq]

theorem splitValue (f : Fn I) (a : Pin I) (x : Word I) {i : I} (free : a i = none) :
    residual f a x ↔
    (lit i false x ∧ residual f (add a i false) x) ∨
    (lit i true x ∧ residual f (add a i true) x) := by
  constructor
  · intro v
    cases e : x i with
    | false => exact .inl ⟨e, (branchValue f a free e).mpr v⟩
    | true => exact .inr ⟨e, (branchValue f a free e).mpr v⟩
  · rintro (⟨h, v⟩ | ⟨h, v⟩)
    · exact (branchValue f a free h).mp v
    · exact (branchValue f a free h).mp v

/- A rank is the remaining expansion height. Equal meanings can come from
   different physical gates, different pin domains or different paths. -/
section Representative

variable {V F : Type} (rank : V → Nat) (value : V → F)

theorem minimum (v : V) :
    ∃ w, value w = value v ∧ ∀ u, value u = value v → rank w ≤ rank u := by
  induction n : rank v using Nat.strongRecOn generalizing v with
  | ind n ih =>
    by_cases h : ∀ u, value u = value v → rank v ≤ rank u
    · exact ⟨v, rfl, h⟩
    apply Classical.byContradiction
    intro no
    apply h
    intro u e
    apply Nat.le_of_not_gt
    intro lt
    obtain ⟨w, eq, low⟩ := ih (rank u) (by omega) u rfl
    exact no ⟨w, eq.trans e, fun t et => low t (et.trans e.symm)⟩

theorem redirects :
    ∃ rep : V → V, (∀ v, value (rep v) = value v) ∧
      (∀ u v, value u = value v → rep u = rep v) ∧
      ∀ v w, rank w < rank (rep v) → rank (rep w) < rank (rep v) := by
  classical
  let P (z : F) (w : V) := value w = z ∧ ∀ u, value u = z → rank w ≤ rank u
  have ex (v : V) : ∃ w, P (value v) w := minimum rank value v
  let rep (v : V) := Classical.choose (ex v)
  have spec (v : V) : P (value v) (rep v) := Classical.choose_spec (ex v)
  refine ⟨rep, fun v => (spec v).1, ?_, ?_⟩
  · intro u v e
    let choose (z : F) (h : ∃ w, P z w) := Classical.choose h
    change choose (value u) (ex u) = choose (value v) (ex v)
    congr 1
  · intro v w h
    exact Nat.lt_of_le_of_lt ((spec w).2 w rfl) h

end Representative
end SmallOverlap

#print axioms SmallOverlap.forget
#print axioms SmallOverlap.localStep
#print axioms SmallOverlap.literalOnly
#print axioms SmallOverlap.prefixRule
#print axioms SmallOverlap.branchDisjoint
#print axioms SmallOverlap.splitValue
#print axioms SmallOverlap.redirects
