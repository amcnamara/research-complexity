import Std

/- Recovering the row from a prefix of a block order.  The set of queries
   may vary on every path. A none leaf means the short transcript did not
   force the selector. -/
namespace ErasureTrace
variable {Q I A M : Type}

inductive Tree (Q : Type) where
  | leaf (b : Option Bool)
  | ask (q : Q) (left right : Tree Q)

abbrev Word (I A : Type) := I → A

variable (owner : Q → I) (readBit : Q → A → Bool)

def walk (x : Word I A) : Tree Q → List I × Option Bool
  | .leaf b => ([], b)
  | .ask q l r =>
      let w := if readBit q (x (owner q)) then walk x r else walk x l
      (owner q :: w.1, w.2)

theorem replay (x y : Word I A) (t : Tree Q)
    (same : ∀ i ∈ (walk owner readBit x t).1, x i = y i) :
    walk owner readBit x t = walk owner readBit y t := by
  induction t with
  | leaf => rfl
  | ask q l r il ir =>
    have eq := same (owner q) (by simp [walk])
    cases h : readBit q (x (owner q)) with
    | false =>
      have k := il (fun i hi => same i (by simp [walk,h,hi]))
      simp [walk, ← eq, h, k]
    | true =>
      have k := ir (fun i hi => same i (by simp [walk,h,hi]))
      simp [walk, ← eq, h, k]

variable (signal : Word I A → M) (z : Word I A → Bool) (p : I)

def Good (b : Bool) : Prop := ∀ x y,
  signal x = signal y → z x = b → z y = b → x p = y p

/-- In a cell given by the physical signal and earlier rows, one realized
    short path supported in those rows forces the whole cell to agree. -/
theorem early (t : Tree Q) (force : ∀ x b, (walk owner readBit x t).2 = some b → z x = b)
    (prev : I → Prop) (x : Word I A) (b : Bool)
    (short : (walk owner readBit x t).2 = some b)
    (seen : ∀ i ∈ (walk owner readBit x t).1, prev i)
    (good : Good signal z p b) :
    ∀ y, signal x = signal y → (∀ i, prev i → x i = y i) → x p = y p := by
  intro y heq hprev
  have eq := replay owner readBit x y t (fun i hi => hprev i (seen i hi))
  exact good x y heq (force x b short) (force y b (by rw [← eq, short]))

theorem two (allGood : ∀ b, Good signal z p b) (x y v : Word I A)
    (xy : signal x = signal y) (xv : signal x = signal v) :
    x p = y p ∨ x p = v p ∨ y p = v p := by
  by_cases h : z x = z y
  · exact Or.inl (allGood (z y) x y xy h rfl)
  by_cases k : z x = z v
  · exact Or.inr (Or.inl (allGood (z v) x v xv k rfl))
  have l : z y = z v := by
    cases a : z x <;> cases b : z y <;> cases c : z v <;> simp_all
  exact Or.inr (Or.inr (allGood (z v) y v (xy.symm.trans xv) l rfl))

/-- The long continuation can silence all rows with an impossible
    exterior without affecting sufficiency on any fixed exterior. -/
theorem fallback {Z : Type} (yes : A → Z → Prop) (trigger : Z → Bool)
    (live : Z → Bool) (exactLive : ∀ y, live y = true ↔ ∃ a, yes a y)
    (index : A → M) (enough : ∀ a b y, index a = index b → (yes a y ↔ yes b y))
    (a b : A) (y : Z)
    (eq : (if trigger y && !(live y) then none else some (index a)) =
          (if trigger y && !(live y) then none else some (index b))) :
    yes a y ↔ yes b y := by
  by_cases liveNow : live y = true
  · exact enough a b y (by simpa [liveNow] using eq)
  · have no : ¬ ∃ x, yes x y := fun ex => liveNow ((exactLive y).mpr ex)
    exact ⟨fun ha => (no ⟨a,ha⟩).elim, fun hb => (no ⟨b,hb⟩).elim⟩

#print axioms replay
#print axioms early
#print axioms two
#print axioms fallback
end ErasureTrace
