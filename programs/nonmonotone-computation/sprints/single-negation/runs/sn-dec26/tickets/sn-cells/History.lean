import Std

/- A trial on one face supplies a positive function of prior history.
   Compare it at the histories of arbitrary bounding raw words. -/
namespace CellHistory

variable {Y V : Type} (le : Y → Y → Prop)
    (prior : Y → V) (answer : Y → Prop) (stage : Y → V → Prop)

def Endpoints : Prop := ∀ y z, le y z →
    (answer y → stage z (prior y)) ∧ (stage y (prior z) → answer z)

def Bounds (lo hi : Y) (wire : V → Prop) : Prop :=
    (∀ y, le y lo → answer y → wire (prior y)) ∧
    (∀ z, le hi z → wire (prior z) → answer z)

theorem leaf (order : ∀ x y z, le x y → le y z → le x z)
    (e : Endpoints le prior answer stage)
    (lo mid hi : Y) (left : le lo mid) (right : le mid hi)
    (wire : V → Prop) (exactOnTrial : ∀ v, wire v ↔ stage mid v) :
    Bounds le prior answer lo hi wire := by
  constructor
  · intro y low ay
    exact (exactOnTrial _).mpr ((e y mid (order _ _ _ low left)).1 ay)
  · intro z high hit
    exact (e mid z (order _ _ _ right high)).2 ((exactOnTrial _).mp hit)

theorem merge (order : ∀ x y z, le x y → le y z → le x z)
    (lo0 hi0 lo1 hi1 : Y) (step : le hi0 hi1)
    (u v : V → Prop)
    (off : Bounds le prior answer lo0 hi0 u)
    (on : Bounds le prior answer lo1 hi1 v) (bit : Bool) :
    Bounds le prior answer (if bit then lo1 else lo0) (if bit then hi1 else hi0)
      (fun h => u h ∨ (bit = true ∧ v h)) := by
  cases bit with
  | false => simpa using off
  | true =>
    constructor
    · intro y low ay
      exact Or.inr ⟨rfl, on.1 y low ay⟩
    · rintro z high (old | ⟨_,new⟩)
      · exact off.2 z (order _ _ _ step high) old
      · exact on.2 z high new

variable (precedes : V → V → Prop)

theorem plug (refl : ∀ y, le y y) (lo hi : Y) (w : V → Prop)
    (bounds : Bounds le prior answer lo hi w)
    (pos : ∀ v v', precedes v v' → w v → w v') (v : V)
    (low : precedes (prior lo) v) (high : precedes v (prior hi)) :
    (answer lo → w v) ∧ (w v → answer hi) :=
  ⟨fun hit => pos _ _ low (bounds.1 lo (refl lo) hit),
    fun hit => bounds.2 hi (refl hi) (pos _ _ high hit)⟩

theorem increasing (e : Endpoints le prior answer stage)
    (correct : ∀ y, stage y (prior y) ↔ answer y)
    (pos : ∀ y v v', precedes v v' → stage y v → stage y v')
    (mono : ∀ y z, le y z → precedes (prior y) (prior z)) :
    ∀ y z, le y z → answer y → answer z := by
  intro y z comp yes
  exact (correct z).mp (pos z _ _ (mono y z comp) ((e y z comp).1 yes))

/- Keep a setting of the exceptional history wires fixed throughout a
    trial tree. Only a matching lower history needs acceptance. For an
    upper history, every smaller setting must preserve rejection. -/
variable {A : Type} (fits : A → V → Prop) (selectBits : V → A)

def Partial (a : A) (lo hi : Y) (w : V → Prop) : Prop :=
    (∀ y, le y lo → selectBits (prior y) = a → answer y → w (prior y)) ∧
    (∀ z, le hi z → fits a (prior z) → w (prior z) → answer z)

theorem fixedLeaf (order : ∀ x y z, le x y → le y z → le x z)
    (e : Endpoints le prior answer stage)
    (pos : ∀ y v v', precedes v v' → stage y v → stage y v')
    (lo mid hi : Y) (left : le lo mid) (right : le mid hi)
    (a : A) (overwrite : V → V)
    (same : ∀ v, selectBits v = a → overwrite v = v)
    (down : ∀ v, fits a v → precedes (overwrite v) v)
    (wire : V → Prop) (trial : ∀ v, wire v ↔ stage mid (overwrite v)) :
    Partial le prior answer fits selectBits a lo hi wire := by
  constructor
  · intro y low eq ay
    apply (trial _).mpr
    rw [same _ eq]
    exact (e y mid (order _ _ _ low left)).1 ay
  · intro z high ok hit
    apply (e mid z (order _ _ _ right high)).2
    exact pos mid _ _ (down _ ok) ((trial _).mp hit)

theorem fixedMerge (order : ∀ x y z, le x y → le y z → le x z)
    (lo0 hi0 lo1 hi1 : Y) (step : le hi0 hi1)
    (a : A) (u v : V → Prop)
    (off : Partial le prior answer fits selectBits a lo0 hi0 u)
    (on : Partial le prior answer fits selectBits a lo1 hi1 v) (bit : Bool) :
    Partial le prior answer fits selectBits a
      (if bit then lo1 else lo0) (if bit then hi1 else hi0)
      (fun h => u h ∨ (bit = true ∧ v h)) := by
  cases bit with
  | false => simpa using off
  | true =>
    constructor
    · intro y low eq ay
      exact Or.inr ⟨rfl, on.1 y low eq ay⟩
    · rintro z high ok (old | ⟨_,new⟩)
      · exact off.2 z (order _ _ _ step high) ok old
      · exact on.2 z high ok new

theorem combine (lo hi : Y) (w : A → V → Prop)
    (ok : ∀ v, fits (selectBits v) v)
    (family : ∀ a, Partial le prior answer fits selectBits a lo hi (w a)) :
    Bounds le prior answer lo hi (fun v => ∃ a, fits a v ∧ w a v) := by
  constructor
  · intro y low ay
    exact ⟨_,ok _,(family _).1 y low rfl ay⟩
  · rintro z high ⟨a,h,hit⟩
    exact (family a).2 z high h hit

/-- On the disagreement set a mixture dominates the correct low
    encoding at true words and is dominated by the correct high
    encoding at false words. -/
theorem mixPort {I : Type} (low high m : I → Prop)
    (left : ∀ i, low i → m i) (right : ∀ i, m i → high i)
    (out : (I → Prop) → Prop)
    (positive : ∀ a b, (∀ i, a i → b i) → out a → out b)
    (a b g : Prop)
    (lowAnswer : ¬g → (out low ↔ a ∨ b ∧ ¬g))
    (highAnswer : g → (out high ↔ a ∨ b ∧ ¬g)) :
    (a ∨ b ∧ out m) ↔ (a ∨ b ∧ ¬g) := by
  constructor
  · rintro (ha | ⟨hb,hit⟩)
    · exact Or.inl ha
    by_cases hg : g
    · exact (highAnswer hg).mp (positive _ _ right hit)
    · exact Or.inr ⟨hb,hg⟩
  · rintro (ha | ⟨hb,no⟩)
    · exact Or.inl ha
    exact Or.inr ⟨hb, positive _ _ left ((lowAnswer no).mpr (.inr ⟨hb,no⟩))⟩

#print axioms mixPort
#print axioms fixedLeaf
#print axioms fixedMerge
#print axioms combine
#print axioms leaf
#print axioms merge
#print axioms plug
#print axioms increasing
end CellHistory
