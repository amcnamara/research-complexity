/- A BitRun describes one held input bit with specified control states at
   its two cuts. 'can d lo hi' means a legal walk of displacement d whose
   relative positions all lie in [lo,hi]. The actual paths need no bound.
   C bounds the chosen representatives and their excursions. -/
namespace BlankTransfer

structure BitRun where
  base : Int
  up : Prop
  down : Prop
  can : Int → Int → Int → Prop

def Enabled (a : BitRun) (e : Int) : Prop :=
  (0 < e → a.up) ∧ (e < 0 → a.down)

def Local (P C : Int) (a : BitRun) : Prop :=
  (-C ≤ a.base ∧ a.base ≤ C) ∧
  ∀ e l h : Int, P ∣ e → Enabled a e →
    l ≤ min 0 e - C → max 0 e + C ≤ h → a.can (a.base + e) l h

def base : List BitRun → Int
  | [] => 0
  | a :: t => a.base + base t

def Up (s : List BitRun) : Prop := ∃ a ∈ s, a.up
def Down (s : List BitRun) : Prop := ∃ a ∈ s, a.down

def Enough (s : List BitRun) (e : Int) : Prop :=
  (0 < e → Up s) ∧ (e < 0 → Down s)

/-- Actual displacement with arbitrary extra multiples of either allowed sign. -/
inductive Seen (P : Int) : List BitRun → Int → Prop
  | nil : Seen P [] 0
  | cons {a : BitRun} {t : List BitRun} {e d : Int}
      (period : P ∣ e) (ok : Enabled a e) (tail : Seen P t d) :
      Seen P (a :: t) (a.base + e + d)

/-- Successive relative intervals translate at every cut. -/
inductive Fits : List BitRun → Int → Int → Int → Prop
  | nil {l h} : l ≤ 0 → 0 ≤ h → Fits [] 0 l h
  | cons {a : BitRun} {t : List BitRun} {u v l h : Int}
      (head : a.can u l h) (tail : Fits t v (l-u) (h-u)) :
      Fits (a :: t) (u+v) l h

theorem signs {P d : Int} {s : List BitRun} (seen : Seen P s d) :
    P ∣ d - base s ∧ Enough s (d - base s) := by
  induction seen with
  | nil => simp [base, Enough]
  | @cons a t e d per ok _ ih =>
    rw [base, show a.base + e + d - (a.base + base t) = e + (d - base t) by omega]
    refine ⟨Int.dvd_add per ih.1, ?_, ?_⟩
    · intro pos
      by_cases he : 0 < e
      · exact ⟨a, by simp, ok.1 he⟩
      obtain ⟨b, hb, up⟩ := ih.2.1 (by omega)
      exact ⟨b, List.mem_cons_of_mem a hb, up⟩
    · intro neg
      by_cases he : e < 0
      · exact ⟨a, by simp, ok.2 he⟩
      obtain ⟨b, hb, down⟩ := ih.2.2 (by omega)
      exact ⟨b, List.mem_cons_of_mem a hb, down⟩

/-- Either all of the excess can go on this bit, or the tail has the sign. -/
private theorem choose (a : BitRun) (t : List BitRun) (e : Int)
    (h : Enough (a :: t) e) : Enabled a e ∨ Enough t e := by
  by_cases he : Enabled a e
  · exact Or.inl he
  right
  constructor
  · intro pos
    obtain ⟨b, hb, up⟩ := h.1 pos
    rcases List.mem_cons.mp hb with rfl | mem
    · exact (he ⟨fun _ => up, fun _ => by omega⟩).elim
    exact ⟨b, mem, up⟩
  · intro neg
    obtain ⟨b, hb, down⟩ := h.2 neg
    rcases List.mem_cons.mp hb with rfl | mem
    · exact (he ⟨fun _ => by omega, fun _ => down⟩).elim
    exact ⟨b, mem, down⟩

theorem realize {P C : Int} (s : List BitRun)
    (ok : ∀ a ∈ s, Local P C a) (e l h : Int) (per : P ∣ e) (support : Enough s e)
    (lo : l ≤ min 0 e - s.length * C) (hi : max 0 e + s.length * C ≤ h) :
    Fits s (base s + e) l h := by
  induction s generalizing e l h with
  | nil =>
    have he : e = 0 := by
      simp [Enough, Up, Down] at support
      omega
    subst e
    simp [base] at lo hi ⊢
    exact Fits.nil lo hi
  | cons a t ih =>
    obtain ⟨⟨low, high⟩, localStep⟩ := ok a (by simp)
    have slack := Int.mul_nonneg (show 0 ≤ (t.length : Int) by omega) (show 0 ≤ C by omega)
    have recTail := ih (fun b hb => ok b (List.mem_cons_of_mem a hb))
    simp only [List.length_cons, Int.natCast_add, Int.natCast_one, Int.add_mul,
      Int.one_mul] at lo hi
    rw [base]
    rcases choose a t e support with now | later
    · rw [show a.base + base t + e = a.base + e + (base t + 0) by omega]
      exact Fits.cons (localStep e l h per now (by omega) (by omega))
        (recTail 0 _ _ (Int.dvd_zero _) (by simp [Enough]) (by omega) (by omega))
    · rw [show a.base + base t + e = a.base + 0 + (base t + e) by omega]
      exact Fits.cons (localStep 0 l h (Int.dvd_zero _) (by simp [Enabled])
        (by omega) (by omega)) (recTail e _ _ per later (by omega) (by omega))

theorem baseBound {P C : Int} (s : List BitRun) (ok : ∀ a ∈ s, Local P C a) :
    -(s.length * C) ≤ base s ∧ base s ≤ s.length * C := by
  induction s with
  | nil => simp [base]
  | cons a t ih =>
    have head := (ok a (by simp)).1
    have tail := ih (fun b hb => ok b (List.mem_cons_of_mem a hb))
    simp only [List.length_cons, Int.natCast_add, Int.natCast_one, Int.add_mul,
      Int.one_mul, base]
    omega

/-- Transfer the displacement of the receiver to the donor's bit sequence.
    Only the donor needs the local bounded-walk guarantees. -/
theorem transplant {P C d : Int} {donor receiver : List BitRun}
    (localOK : ∀ a ∈ donor, Local P C a)
    (same : base donor = base receiver)
    (up : Up receiver → Up donor) (down : Down receiver → Down donor)
    (seen : Seen P receiver d) :
    Fits donor d (min 0 d - 2 * (donor.length * C))
                 (max 0 d + 2 * (donor.length * C)) := by
  obtain ⟨per, avail⟩ := signs seen
  have supports : Enough donor (d - base receiver) :=
    ⟨fun h => up (avail.1 h), fun h => down (avail.2 h)⟩
  have bound := baseBound donor localOK
  have h := realize donor localOK (d - base receiver)
    (min 0 d - 2 * (donor.length * C)) (max 0 d + 2 * (donor.length * C))
    per supports (by omega) (by omega)
  rwa [show base donor + (d - base receiver) = d by omega] at h

#print axioms signs
#print axioms realize
#print axioms baseBound
#print axioms transplant

end BlankTransfer
