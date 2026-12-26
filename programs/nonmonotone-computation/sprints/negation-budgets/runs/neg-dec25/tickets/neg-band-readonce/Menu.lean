import Std

/- The common wiring sees both answers at each ordered site.
   Formalize the implication used to reconstruct even a single successful bit.
   Sampling, costs, and the entropy of records are separate in information.md. -/
namespace BandMenu
open Classical
variable {I A : Type}

abbrev Word (I : Type) := I → Prop
def sub (x y : Word I) := ∀ i, x i → y i

structure Query (I A : Type) where
  data : Word I
  selects : A → Prop
  conflict : Prop
  unique : ¬conflict → ∀ i j, selects i → selects j → i = j

structure Ordered (u v : Query I A) : Prop where
  bits : sub u.data v.data
  address : ∀ i, u.selects i → v.selects i
  double : u.conflict → v.conflict

variable (G : Word I → Prop) (X Y : A → Word I)

def payload (r : A → Prop) (u : Query I A) :=
  u.conflict ∨ ∃ j, u.selects j ∧
    ((r j ∧ (G u.data ∨ sub (X j) u.data)) ∨
     (¬r j ∧ G u.data ∧ ¬sub u.data (Y j)))

def hit (r : A → Prop) (u : Query I A) (j : A) :=
  ¬u.conflict ∧ u.selects j ∧
    ((r j ∧ G u.data ∧ sub u.data (Y j)) ∨
     (¬r j ∧ ¬G u.data ∧ sub (X j) u.data))

def answers (r s : A → Prop) (u v : Query I A) :=
  ((G u.data ∧ payload G X Y r u) → (G v.data ∧ payload G X Y s v)) ∧
  ((G u.data ∨ payload G X Y r u) → (G v.data ∨ payload G X Y s v))

variable {G X Y}
variable {r s : A → Prop} {u v : Query I A}

theorem oneSite (inc : ∀ x y, sub x y → G x → G y)
    (ord : Ordered u v)
    (tags : ∀ j, hit G X Y r u j ∨ hit G X Y s v j → (r j ↔ s j)) :
    answers G X Y r s u v := by
  have up := inc _ _ ord.bits
  have main : payload G X Y r u → ¬payload G X Y s v →
      ¬G u.data ∧ G v.data := by
    intro yes no
    have nv : ¬v.conflict := fun h => no (.inl h)
    have nu : ¬u.conflict := fun h => nv (ord.double h)
    obtain ⟨j, hu, h⟩ := yes.resolve_left nu
    have hv := ord.address j hu
    have ban : ¬((s j ∧ (G v.data ∨ sub (X j) v.data)) ∨
        (¬s j ∧ G v.data ∧ ¬sub v.data (Y j))) :=
      fun h' => no (.inr ⟨j,hv,h'⟩)
    have below : sub (X j) u.data → sub (X j) v.data :=
      fun hx i hi => ord.bits i (hx i hi)
    have above : sub v.data (Y j) → sub u.data (Y j) :=
      fun hy i hi => hy i (ord.bits i hi)
    have lifted : G v.data ∨ sub (X j) v.data := by
      rcases h with ⟨_,hg|hx⟩ | ⟨_,hg,_⟩
      · exact .inl (up hg)
      · exact .inr (below hx)
      · exact .inl (up hg)
    have ns : ¬s j := fun sj => ban (.inl ⟨sj,lifted⟩)
    have bound : G v.data → sub v.data (Y j) :=
      fun hg => byContradiction (fun ne => ban (.inr ⟨ns,hg,ne⟩))
    rcases h with ⟨rj,hw⟩ | ⟨_,hg,ne⟩
    · constructor
      · intro hg
        have mark : hit G X Y r u j :=
          ⟨nu,hu,.inl ⟨rj,hg,above (bound (up hg))⟩⟩
        exact ns ((tags j (.inl mark)).mp rj)
      · apply byContradiction
        intro low
        have mark : hit G X Y s v j :=
          ⟨nv,hv,.inr ⟨ns,low,below (hw.resolve_left (fun hg => low (up hg)))⟩⟩
        exact ns ((tags j (.inr mark)).mp rj)
    · exact False.elim (ne (above (bound (up hg))))
  constructor
  · rintro ⟨hg,hp⟩
    exact ⟨up hg,byContradiction (fun no => (main hp no).1 hg)⟩
  · rintro (hg|hp)
    · exact .inl (up hg)
    · by_cases yes : payload G X Y s v
      · exact .inr yes
      · exact .inl (main hp yes).2

structure Run (I A : Type) where
  site : Nat → Query I A
  output : Prop

variable (G X Y) in
structure Causal (r s : A → Prop) (l h : Run I A) (q : Nat) : Prop where
  query : ∀ t, t < q → (∀ j, j < t → answers G X Y r s (l.site j) (h.site j)) →
    Ordered (l.site t) (h.site t)
  result : (∀ j, j < q → answers G X Y r s (l.site j) (h.site j)) →
    l.output → h.output

theorem recoverBit {q : Nat} {l h : Run I A} {i : A}
    (inc : ∀ x y, sub x y → G x → G y)
    (causal : Causal G X Y r s l h q)
    (tags : ∀ j t, t < q →
      hit G X Y r (l.site t) j ∨ hit G X Y s (h.site t) j → (r j ↔ s j))
    (left : l.output ↔ r i) (right : h.output ↔ s i) :
    r i → s i := by
  have step : ∀ t, t ≤ q → ∀ j, j < t → answers G X Y r s (l.site j) (h.site j) := by
    intro t
    induction t with
    | zero => exact fun _ j lt => False.elim (Nat.not_lt_zero j lt)
    | succ t ih =>
      intro cap j lt
      have prev := ih (Nat.le_of_succ_le cap)
      rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ lt) with smaller | eq
      · exact prev j smaller
      · subst j
        exact oneSite inc (causal.query t cap prev) (fun k => tags k t cap)
  exact fun ri => right.mp (causal.result (step q (Nat.le_refl q)) (left.mpr ri))

#print axioms oneSite
#print axioms recoverBit
end BandMenu
