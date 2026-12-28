import Std

/-!
Intersection and external-star steps of stars.md. Incidence data below
need only the indicated local properties of a disjoint collection of links.
There is no regularity, girth or finiteness premise.
-/
namespace MatchedStars
variable {V : Type}

structure Graph (V : Type) where
  E : V → V → Prop
  flip : ∀ {x y}, E x y → E y x
  /-- Away from two fixed distinct neighbours at most one neighbour remains. -/
  third : ∀ {x a b y z}, E x a → E x b → a ≠ b →
    E x y → E x z → y ≠ a → y ≠ b → z ≠ a → z ≠ b → y = z

variable {G : Graph V}

/-- A selected star has three tips. For each such tip the centre and
    selected middle edge use two distinct incidences. -/
structure Family (G : Graph V) where
  centre : V → Prop
  taken : V → Prop
  inSet : ∀ {s}, centre s → taken s
  tip : ∀ {s a}, centre s → G.E s a → taken a
  unique : ∀ {s t a}, centre s → centre t → G.E s a → G.E t a → s = t
  middle : V → V → Prop
  used : ∀ {s a}, centre s → G.E s a →
    ∃ m, G.E a m ∧ middle a m ∧ m ≠ s ∧ taken m
  casesOnVertex : ∀ {a}, taken a → centre a ∨ ∃ s, centre s ∧ G.E s a

/-- The only properties of a new link needed in the intersection proof. -/
structure Link (G : Graph V) where
  centre : V → Prop
  has : V → Prop
  arm : V → V → Prop
  atVertex : ∀ {x y}, arm x y → has y
  road : ∀ {x y}, arm x y → G.E x y
  full : ∀ {x y}, centre x → G.E x y → arm x y
  internal : ∀ {x}, has x → ¬centre x → ∃ y, centre y ∧ arm x y
  two : ∀ {x}, has x → ∃ y z, arm x y ∧ arm x z ∧ y ≠ z

variable (F : Family G) (L : Link G)
def Avoids := ∀ ⦃x y⦄, F.middle x y → ¬ L.arm x y

theorem centre_of_meeting (avoid : Avoids F L) {s}
    (hs : F.centre s) (h : L.has s) : L.centre s := by
  apply Classical.byContradiction
  intro hn
  obtain ⟨a, ha, e⟩ := L.internal h hn
  obtain ⟨m, em, mid, _, _⟩ := F.used hs (L.road e)
  exact avoid mid (L.full ha em)

theorem spoke (avoid : Avoids F L) {s a}
    (hs : F.centre s) (edge : G.E s a) (h : L.has a) : L.arm a s := by
  apply Classical.byContradiction
  intro hn
  obtain ⟨m, em, mid, ne, _⟩ := F.used hs edge
  obtain ⟨u, v, eu, ev, diff⟩ := L.two h
  have other : ∀ w, L.arm a w → w ≠ s ∧ w ≠ m := by
    intro w ew
    exact ⟨fun eq => hn (eq ▸ ew), fun eq => avoid mid (eq ▸ ew)⟩
  exact diff (G.third (G.flip edge) em (Ne.symm ne) (L.road eu) (L.road ev)
    (other _ eu).1 (other _ eu).2 (other _ ev).1 (other _ ev).2)

theorem intersection (avoid : Avoids F L) {x} (old : F.taken x) (new : L.has x) :
    ∃ s, F.centre s ∧ L.centre s ∧ (x = s ∨ G.E s x) := by
  rcases F.casesOnVertex old with hs | ⟨s, hs, e⟩
  · exact ⟨x, hs, centre_of_meeting F L avoid hs new, Or.inl rfl⟩
  · have mem := L.atVertex (spoke F L avoid hs e new)
    exact ⟨s, hs, centre_of_meeting F L avoid hs mem, Or.inr e⟩

/-- An external star matched to the original side s of a selected link. -/
structure External (F : Family G) (s x : V) : Prop where
  origin : F.centre s
  outside : ¬F.taken x
  free : ∀ {b}, G.E x b → ¬F.taken b
  forward : ∀ {a}, G.E s a → ∃ b, G.E a b ∧ G.E x b
  backward : ∀ {b}, G.E x b → ∃ a, G.E s a ∧ G.E b a

theorem same_source {s t x y b} (hx : External F s x) (hy : External F t y)
    (diff : x ≠ y) (ex : G.E x b) (ey : G.E y b) : s = t := by
  obtain ⟨u, eu, bu⟩ := hx.backward ex
  obtain ⟨v, ev, bv⟩ := hy.backward ey
  have hu := F.tip hx.origin eu
  have hv := F.tip hy.origin ev
  have equal := G.third (G.flip ex) (G.flip ey) diff bu bv
    (fun h => hx.outside (h ▸ hu)) (fun h => hy.outside (h ▸ hu))
    (fun h => hx.outside (h ▸ hv)) (fun h => hy.outside (h ▸ hv))
  subst v
  exact F.unique hx.origin hy.origin eu ev

theorem forced_target {s x y b} (hx : External F s x) (hy : External F s y)
    (ex : G.E x b) : G.E y b := by
  obtain ⟨a, ea, ba⟩ := hx.backward ex
  obtain ⟨c, ac, yc⟩ := hy.forward ea
  obtain ⟨m, am, _, ne, hm⟩ := F.used hx.origin ea
  have hs := F.inSet hx.origin
  have equal := G.third (G.flip ea) am (Ne.symm ne) (G.flip ba) ac
    (fun h => hx.free ex (h.symm ▸ hs)) (fun h => hx.free ex (h.symm ▸ hm))
    (fun h => hy.free yc (h.symm ▸ hs)) (fun h => hy.free yc (h.symm ▸ hm))
  exact equal.symm ▸ yc

theorem twins {s t x y b} (hx : External F s x) (hy : External F t y)
    (diff : x ≠ y) (ex : G.E x b) (ey : G.E y b) :
    s = t ∧ ∀ u, G.E x u ↔ G.E y u := by
  have eq := same_source F hx hy diff ex ey
  subst t
  exact ⟨rfl, fun _ => ⟨forced_target F hx hy, forced_target F hy hx⟩⟩

end MatchedStars

#print axioms MatchedStars.intersection
#print axioms MatchedStars.twins
