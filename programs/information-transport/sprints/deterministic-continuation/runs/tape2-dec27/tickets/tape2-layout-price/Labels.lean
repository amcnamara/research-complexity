import Std

namespace TagPrice

/-- External pins also allow distinct fixed padding for unused inputs. -/
inductive Pin (I G : Type)
  | input (i : I)
  | gate (g : G)

structure Row (I G : Type) where
  op : Nat
  first : Pin I G
  second : Pin I G

variable {I G L : Type}

def Pin.rename (f : G → L) : Pin I G → Pin I L
  | .input i => .input i
  | .gate g => .gate (f g)

def Row.rename (f : G → L) (r : Row I G) : Row I L :=
  ⟨r.op, r.first.rename f, r.second.rename f⟩

def Earlier (rank : G → Nat) (x : G) : Pin I G → Prop
  | .input _ => True
  | .gate y => rank y < rank x

theorem samePin (rank : G → Nat) (x : G) (f g : G → L)
    (ih : ∀ y, rank y < rank x → f y = g y)
    (p : Pin I G) (small : Earlier rank x p) : p.rename f = p.rename g := by
  cases p with
  | input _ => rfl
  | gate y => simp only [Pin.rename, ih y small]

/-- There is at most one labelling into a given printed array of distinct rows.
    The array itself need not be in a topological order. -/
theorem uniqueLabels (node : G → Row I G) (rank : G → Nat)
    (dag : ∀ x, Earlier rank x (node x).first ∧ Earlier rank x (node x).second)
    (printed : L → Row I L) (distinct : ∀ a b, printed a = printed b → a = b)
    (f g : G → L)
    (hf : ∀ x, printed (f x) = (node x).rename f)
    (hg : ∀ x, printed (g x) = (node x).rename g) :
    ∀ x, f x = g x := by
  have aux : ∀ n x, rank x < n → f x = g x := by
    intro n
    induction n with
    | zero => intro x hx; omega
    | succ n ih =>
      intro x hx
      have smaller : ∀ y, rank y < rank x → f y = g y := by
        intro y hy
        exact ih y (by omega)
      apply distinct
      rw [hf, hg]
      simp only [Row.rename, samePin rank x f g smaller _ (dag x).1,
                 samePin rank x f g smaller _ (dag x).2]
  exact fun x => aux (rank x + 1) x (by omega)

#print axioms uniqueLabels
end TagPrice
