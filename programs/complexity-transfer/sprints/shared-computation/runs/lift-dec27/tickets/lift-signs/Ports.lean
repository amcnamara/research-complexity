import Std

/- Boolean words are represented by their sets of one positions.
   A port includes a clause occurrence and its ordered triple of addresses. -/
namespace TwoPorts

abbrev Row (I : Type) := I → Bool
abbrev Table (I : Type) := I → Bool → Bool
abbrev Port (C : Type) := C × (Fin 3 → Bool)
abbrev Word (C : Type) := Port C → Prop

variable {I C : Type} (s : C → Fin 3 → I) (f : C → Fin 3 → Bool)

def readAt (a : Row I) (b : Table I) (i : I) := b i (a i)
def bad (z : Row I) (c : C) := ∀ k, z (s c k) = f c k
def X (a : Row I) : Word C := fun p => ∀ k, a (s p.1 k) = p.2 k
def Y (b : Table I) : Word C := fun p => ¬ ∀ k, b (s p.1 k) (p.2 k) = f p.1 k

theorem legal (a : Row I) (b : Table I) (p : Port C) (onRow : X s a p) :
    ¬ Y s f b p ↔ bad s f (readAt a b) p.1 := by
  unfold Y
  constructor
  · intro h k
    have allSlots := Classical.byContradiction h
    unfold readAt
    rw [onRow k]
    exact allSlots k
  · intro h noMatch
    apply noMatch
    intro k
    rw [← onRow k]
    exact h k

theorem witnesses (a : Row I) (b : Table I) (c : C) :
    bad s f (readAt a b) c ↔ ∃ t, X s a (c,t) ∧ ¬ Y s f b (c,t) := by
  constructor
  · intro h
    let p : Port C := (c,fun k => a (s c k))
    have hx : X s a p := fun _ => rfl
    exact ⟨p.2,hx,(legal s f a b p hx).mpr h⟩
  · rintro ⟨t,hx,hy⟩
    exact (legal s f a b (c,t) hx).mp hy

def closure (w : Word C) := ∃ a, ∀ p, X s a p → w p
def increasing (G : Word C → Prop) :=
  ∀ u v, (∀ p, u p → v p) → G u → G v

theorem upwards : increasing (closure s) := by
  rintro _ _ h ⟨a,ha⟩
  exact ⟨a,fun p hp => h p (ha p hp)⟩

theorem accepts (a : Row I) : closure s (X s a) :=
  ⟨a,fun _ h => h⟩

theorem least (G : Word C → Prop) (mono : increasing G)
    (pos : ∀ a, G (X s a)) (w : Word C) (hw : closure s w) : G w := by
  obtain ⟨a,ha⟩ := hw
  exact mono _ _ ha (pos a)

theorem rejects (unsat : ∀ z, ∃ c, bad s f z c) (b : Table I) :
    ¬ closure s (Y s f b) := by
  rintro ⟨a,ha⟩
  obtain ⟨c,hc⟩ := unsat (readAt a b)
  obtain ⟨t,hx,hy⟩ := (witnesses s f a b c).mp hc
  exact hy (ha (c,t) hx)

/-- The negative word obtained by repeating a private assignment. -/
theorem isolated (z : Row I) (c : C) (hz : ∀ d, bad s f z d ↔ d = c)
    (p : Port C) : Y s f (fun i _ => z i) p ↔ p.1 ≠ c :=
  not_congr (hz p.1)

def erase (Z w : Word C) : Word C := fun p => ¬ Z p ∧ w p

theorem hits (Z : Word C) (meets : ∀ a, ∃ p, Z p ∧ X s a p) :
    (∀ a, ∃ p, Z p ∧ X s a p) ∧
    ∀ b, ¬ ∃ p, Z p ∧ erase Z (Y s f b) p := by
  refine ⟨meets,?_⟩
  rintro _ ⟨_,hz,hy⟩
  exact hy.1 hz

/-- Use a fixed group label r for the original bits on the selected variables.
    The new table depends just on r, the selected variables and the old table. -/
def clamp (S : I → Bool) (w a : Row I) : Row I := fun i => if S i then w i else a i
def repeatAt (S : I → Bool) (r : Row I) (b : Table I) : Table I :=
  fun i j => if S i then b i (r i) else b i j

theorem keep (S : I → Bool) (w a r : Row I) (b : Table I)
    (group : ∀ i, S i = true → a i = r i) :
    readAt (clamp S w a) (repeatAt S r b) = readAt a b := by
  funext i
  cases h : S i with
  | false => simp [readAt,clamp,repeatAt,h]
  | true => simp [readAt,clamp,repeatAt,h,group i h]

theorem pullback (Z : Word C) (S : I → Bool) (w a r : Row I) (b : Table I)
    (covers : ∀ p, Z p → ∀ k, S (s p.1 k) = true)
    (avoids : ∀ p, Z p → ¬ X s w p)
    (group : ∀ i, S i = true → a i = r i)
    (p : Port C) (hx : X s (clamp S w a) p)
    (hy : ¬ erase Z (Y s f (repeatAt S r b)) p) :
    bad s f (readAt a b) p.1 := by
  have outside : ¬ Z p := by
    intro h
    apply avoids p h
    intro k
    simpa [clamp,covers p h k] using hx k
  have hy' : ¬ Y s f (repeatAt S r b) p := fun h => hy ⟨outside,h⟩
  have hv := (legal s f _ _ p hx).mp hy'
  rw [keep S w a r b group] at hv
  exact hv

/-- On a constant part of a column, changing the addresses in that part
    preserves all selected values, including values used in other clauses. -/
theorem constantPart (S : I → Bool) (a w : Row I) (b : Table I)
    (fixed : ∀ i, S i = true → ∀ j k, b i j = b i k) :
    readAt (clamp S w a) b = readAt a b := by
  funext i
  cases h : S i with
  | false => simp [readAt,clamp,h]
  | true => exact fixed i h _ _

/-- The replacement column v may depend on the old column, as may the
    avoiding address pattern w. Only losses, not insertions, need protection. -/
theorem alternative (S : I → Bool) (a w : Row I) (b : Table I) (v : Word C)
    (fixed : ∀ i, S i = true → ∀ j k, b i j = b i k)
    (covered : ∀ p, Y s f b p → ¬ v p → ∀ k, S (s p.1 k) = true)
    (avoids : ∀ p, Y s f b p → ¬ v p → ¬ X s w p)
    (p : Port C) (hx : X s (clamp S w a) p) (hv : ¬ v p) :
    bad s f (readAt a b) p.1 := by
  have hy : ¬ Y s f b p := by
    intro h
    apply avoids p h hv
    intro k
    simpa [clamp,covered p h hv k] using hx k
  have hb := (legal s f _ _ p hx).mp hy
  rw [constantPart S a w b fixed] at hb
  exact hb

/-- For either fixed address of the shared variable, the other two
    addresses of each clause vary independently. -/
theorem rowCover {A B : Type} (main : A → Prop) (test : B → Prop) :
    (∀ u v, main u ∨ test v) ↔ (∀ u, main u) ∨ (∀ v, test v) := by
  constructor
  · intro h
    by_cases m : ∀ u, main u
    · exact Or.inl m
    · refine Or.inr (fun v => Classical.byContradiction (fun e => m ?_))
      exact fun u => (h u v).resolve_right e
  · rintro (h | h) u v
    · exact Or.inl (h u)
    · exact Or.inr (h v)

#print axioms legal
#print axioms witnesses
#print axioms upwards
#print axioms accepts
#print axioms least
#print axioms rejects
#print axioms isolated
#print axioms hits
#print axioms keep
#print axioms pullback
#print axioms constantPart
#print axioms alternative
#print axioms rowCover

end TwoPorts
