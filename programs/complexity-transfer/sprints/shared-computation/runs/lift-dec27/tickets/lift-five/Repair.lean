import Std

namespace Repair

/-- Every additional pair uses the same two pad variables in all
    children. Tests on the third variable are in falsifying polarity. -/
abbrev Addr := Bool × Bool
abbrev Label := Bool × Bool

def select (u w : Bool → Bool) (a : Addr) : Label := (u a.1, w a.2)

def reachable (u w : Bool → Bool) (l : Label) := ∃ a, select u w a = l

def edited (u w : Bool → Bool) (bad : Label → Bool → Prop)
    (l : Label) (a : Addr) (t : Bool) :=
  select u w a = l ∧ ¬ bad l t

/-- Pick exactly one child for each pad-address pair. In that child
    at most one of the two third addresses needs editing. This works
    even with constant pads or a repeated third literal. -/
theorem four (u w : Bool → Bool) (bad : Label → Bool → Prop)
    (active : ∀ l, reachable u w l → ∃ t, bad l t) :
    ∃ pay : Addr → Bool, ∀ a t,
      (bad (select u w a) t ∨ edited u w bad (select u w a) a t) ∧
      (∀ l, edited u w bad l a t → l = select u w a ∧ t = pay a) := by
  classical
  have h (a : Addr) : ∃ b, bad (select u w a) b :=
    active _ ⟨a,rfl⟩
  refine ⟨fun a => !(h a).choose, ?_⟩
  intro a t
  constructor
  · by_cases b : bad (select u w a) t
    · exact Or.inl b
    · exact Or.inr ⟨rfl,b⟩
  · rintro l ⟨rfl,hn⟩
    refine ⟨rfl,?_⟩
    have ne : t ≠ (h a).choose := fun e => hn (e.symm ▸ (h a).choose_spec)
    cases t <;> cases e : (h a).choose <;> simp_all

/-- A finite tree of replacements whose root is active contains a
    replacement for which all reachable children are final. -/
theorem descend {C : Type} (active split : C → Prop) (height : C → Nat)
    (child : C → Addr → C)
    (inheritance : ∀ c, active c → split c → ∀ a,
      active (child c a) ∧ height (child c a) < height c)
    (root : C) (hr : active root) (hs : split root) :
    ∃ c, active c ∧ split c ∧ ∀ a, active (child c a) ∧ ¬ split (child c a) := by
  classical
  suffices ∀ n c, height c < n → active c → split c →
      ∃ d, active d ∧ split d ∧ ∀ a, active (child d a) ∧ ¬ split (child d a) from
    this (height root + 1) root (by omega) hr hs
  intro n
  induction n with
  | zero => intro c lt; omega
  | succ n ih =>
    intro c lt hc sc
    by_cases e : ∃ a, split (child c a)
    · obtain ⟨a,sa⟩ := e
      obtain ⟨ha,la⟩ := inheritance c hc sc a
      exact ih _ (by omega) ha sa
    · exact ⟨c,hc,sc,fun a => ⟨(inheritance c hc sc a).1,fun sa => e ⟨a,sa⟩⟩⟩

/-- For each selected active clause retain a mixed variable and the
    address demanded by that clause. All the selected demands agree at
    shared variables if they come from jointly unate short clauses or
    from private pivots. No hypothesis on unselected bits is needed. -/
theorem conflict {C I : Type} (live short : C → Prop) (hit : (I → Bool) → C → Prop)
    (i : C → I) (b : C → Bool)
    (required : ∀ a c, hit a c → live c ∧ a (i c) = b c)
    (unate : ∀ c d, live c → live d → short c → short d → i c = i d → b c = b d)
    (priv : ∀ c d, live c → live d → ¬ short c → i c = i d → c = d)
    (covers : ∀ a, ∃ c, hit a c) : False := by
  classical
  let a := fun x => if ∃ c, live c ∧ i c = x ∧ b c = false then true else false
  obtain ⟨c,hc⟩ := covers a
  obtain ⟨lc,bc⟩ := required a c hc
  by_cases e : ∃ d, live d ∧ i d = i c ∧ b d = false
  · have et : b c = true := by simpa [a,e] using bc.symm
    obtain ⟨d,ld,ed,bd⟩ := e
    have he : b c = b d := by
      by_cases sc : short c
      · by_cases sd : short d
        · exact unate c d lc ld sc sd ed.symm
        · rw [priv d c ld lc sd ed]
      · rw [priv c d lc ld sc ed.symm]
    simp [et,bd] at he
  · have ef : b c = false := by simpa [a,e] using bc.symm
    exact e ⟨c,lc,rfl,ef⟩

#print axioms four
#print axioms descend
#print axioms conflict
end Repair
