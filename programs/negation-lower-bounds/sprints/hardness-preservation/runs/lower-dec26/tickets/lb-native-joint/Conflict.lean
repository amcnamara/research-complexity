import Std

/-! Abstract certificate check for the two-bank counterexample. Fixed
edges are incorporated into the certificate predicates. -/
namespace Conflict

section Pivot
variable {E M : Type} (atEdge : M → E → Prop)

def full (x : E → Prop) : Prop :=
  ∃ m, ∀ i, atEdge m i → x i

def ordinary (x : E → Prop) (j : E) (y : Prop) : Prop :=
  ∃ m, (∀ i, atEdge m i → x i) ∧ (atEdge m j → y)

def bypass (x : E → Prop) (j : E) (y : Prop) : Prop :=
  ∃ m, atEdge m j ∧ (∀ i, atEdge m i → i ≠ j → x i) ∧ (x j ∨ y)

def erase (x : E → Prop) (j : E) := fun i => x i ∧ i ≠ j

/-- A pivotal flag at the first selector and either constant at the
dispersed occurrence. The two outcomes require different inputs. -/
theorem pivot (x : E → Prop) (j : E) (y : Prop)
    (yes : full atEdge x) (no : ¬full atEdge (erase x j)) :
    ∃ z, (z = x ∨ z = erase x j) ∧
      ¬ordinary atEdge z j y ∧ bypass atEdge z j y := by
  have must : ∀ m, (∀ i, atEdge m i → x i) → atEdge m j := by
    intro m h
    apply Classical.byContradiction
    intro hn
    exact no ⟨m, fun i hi => ⟨h i hi, fun eq => hn (eq ▸ hi)⟩⟩
  obtain ⟨m,hm⟩ := yes
  have usej := must m hm
  by_cases hy : y
  · exact ⟨erase x j, Or.inr rfl, fun ⟨m',h',_⟩ => no ⟨m',h'⟩,
      m,usej,fun i hi ne => ⟨hm i hi,ne⟩,Or.inr hy⟩
  · exact ⟨x, Or.inl rfl, fun ⟨m',h',g⟩ => hy (g (must m' h')),
      m,usej,fun i hi _ => hm i hi,Or.inl (hm j usej)⟩

/-- Without a full matching, an existing successful bypass can be
reused with a new helper. It already excludes every ordinary witness. -/
theorem onlyBypass (x : E → Prop) (j : E) (y : Prop)
    (no : ¬full atEdge x) (can : bypass atEdge x j y) :
    ¬ordinary atEdge x j y ∧ bypass atEdge x j y :=
  ⟨fun ⟨m,h,_⟩ => no ⟨m,h⟩,can⟩
end Pivot

section Groups
variable {B L G : Type}

structure Table (B L : Type) where
  owner : L → B
  sees : B → L → Prop
  required : B → L → Prop
  wins : B → (L → Prop) → Prop
  necessary : ∀ b X, wins b X → ∀ u, required b u → X u
  enough : ∀ b X Y, wins b X → (∀ u, sees b u → X u → Y u) → wins b Y
  foreign : ∀ c u, sees c u → owner u ≠ c → required (owner u) u

variable (t : Table B L)

def accepts (X : L → Prop) := ∃ b, t.wins b X

def add (X : L → Prop) (u : L) := fun v => X v ∨ v = u

/-- Necessary property of an OR on disjoint alphabets rejecting zero.
Unused variables may be colored arbitrarily. -/
def localizes (color : L → G) :=
  ∀ X, accepts t X → ∃ g, accepts t (fun u => X u ∧ color u = g)

theorem fromOr (color : L → G) (f : G → (L → Prop) → Prop)
    (exactOr : ∀ X, accepts t X ↔ ∃ g, f g X)
    (locality : ∀ g X Y, (∀ u, color u = g → (X u ↔ Y u)) → (f g X ↔ f g Y)) :
    localizes t color := by
  intro X h
  obtain ⟨g,hg⟩ := (exactOr X).mp h
  refine ⟨g, (exactOr _).mpr ⟨g, (locality g X _ ?_).mp hg⟩⟩
  intro u hu
  exact ⟨fun hx => ⟨hx,hu⟩, And.left⟩

/-- A background of arbitrary fixed ones is already included in t.
The helper is seen only by its owner a and the intended recipient b. -/
theorem twoOwners (color : L → G) (a b : B) (u r s : L) (X : L → Prop)
    (privateX : ∀ v, X v → t.owner v = b)
    (safe : ¬ accepts t (t.required b))
    (usesR : t.required b r) (different : color r ≠ color u)
    (usesS : t.required a s) (missing : ¬add X u s)
    (audience : ∀ c, t.sees c u → c = a ∨ c = b)
    (blocked : ¬ t.wins b X)
    (mixed : t.wins b (add X u)) :
    ¬ localizes t color := by
  intro loc
  obtain ⟨g,c,hc⟩ := loc _ ⟨b,mixed⟩
  by_cases cb : c = b
  · subst c
    have hr := (t.necessary b _ hc r usesR).2
    apply blocked
    apply t.enough b _ _ hc
    intro v _ hv
    rcases hv with ⟨hv,he⟩
    rcases hv with h | h
    · exact h
    · subst v
      exact False.elim (different (hr.trans he.symm))
  by_cases ca : c = a
  · subst c
    exact missing (t.necessary a _ hc s usesS).1
  apply safe
  refine ⟨c,t.enough c _ _ hc ?_⟩
  intro v read hv
  rcases hv.1 with h | h
  · have own := privateX v h
    have req := t.foreign c v read (fun eq => cb (eq.symm.trans own))
    rw [own] at req
    exact req
  · subst v
    exact False.elim ((audience c read).elim ca cb)
end Groups

#print axioms pivot
#print axioms onlyBypass
#print axioms fromOr
#print axioms twoOwners
end Conflict
