import Colors

/- Threshold readouts with arbitrary overlap. The sampled rows, their
   private positions, the cap on exceptional intersections and the
   positive control are inputs to this deterministic theorem. -/
namespace ThresholdSlots
variable {X J I K B : Type}

abbrev Word (X : Type) := X → Bool
def cnt (w : Word X) (a : List X) := (a.filter w).length

theorem cnt_le (w v : Word X) (a : List X)
    (h : ∀ x ∈ a, w x = true → v x = true) : cnt w a ≤ cnt v a := by
  induction a with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    have tail := ih fun y hy => h y (by simp [hy])
    have head := h x (by simp)
    unfold cnt at *
    cases hw : w x <;> cases hv : v x <;> simp_all <;> omega

/-- D separates short and long supports. The cut on a long support
    is floor(u * length / 2). The last hypothesis bounds any incident
    long intersection, trivially for lengths above 2k/u. -/
theorem keep (w n r : Word X) (x : X) (a : List X) (b D cut : Nat)
    (hole : ∀ y, w y = true → y ≠ x → n y = true)
    (back : ∀ y, r y = true → n y = true)
    (wired : x ∈ a → a.length ≠ 1)
    (hit : x ∈ a → 2 ≤ a.length → a.length ≤ D → b = 1 → ∃ y ∈ a, r y = true)
    (pair : x ∈ a → 2 ≤ a.length → a.length ≤ D → cnt w a ≤ 1)
    (high : D < a.length → cut ≤ cnt r a)
    (sparse : x ∈ a → 2 ≤ a.length → D < a.length → cnt w a ≤ cut) :
    b ≤ cnt w a → b ≤ cnt n a := by
  intro pass
  by_cases mem : x ∈ a
  · have ge := List.length_pos_of_mem mem
    have two : 2 ≤ a.length := by have := wired mem; omega
    have lift := cnt_le r n a fun y _ => back y
    by_cases short : a.length ≤ D
    · have one := pair mem two short
      by_cases hb : b = 1
      · obtain ⟨y,hy,ry⟩ := hit mem two short hb
        have : 0 < cnt r a := List.length_pos_of_mem (List.mem_filter.mpr ⟨hy,ry⟩)
        omega
      omega
    have lo := high (by omega)
    have up := sparse mem two (by omega)
    omega
  apply Nat.le_trans pass
  apply cnt_le
  exact fun y hy wy => hole y wy (fun e => mem (e ▸ hy))

def data (A : J → K → List X) (b : J → K → Nat)
    (w : Word X) (j : J) (z : K) : Bool := decide (b j z ≤ cnt w (A j z))

def answers (A : J → K → List X) (b : J → K → Nat)
    (read : J → Word K → Bool) (w : Word X) (j : J) := read j (data A b w j)

/-- Apply the fall analysis to all slots and compare all actual answers.
    A may give every observer a different list of supports. -/
theorem compare (first : J) (js : List J) (allJ : ∀ j, j ∈ js)
    (cs : List (Word J)) (xs : List I) (distinct : xs.Nodup)
    (many : cs.length * (js.length - 1) < xs.length)
    (h : Word X → Prop) (g : Word X → B) (read : J → Word K → Bool)
    (mono : ∀ j v w, (∀ z, v z = true → w z = true) → read j v = true → read j w = true)
    (W : I → Word X) (N : (I → J) → Word X) (R : Word X) (pt : I → J → X)
    (A : J → K → List X) (b cut : J → K → Nat) (D : Nat)
    (cover : ∀ i ∈ xs, answers A b read (W i) ∈ cs)
    (win : ∀ i ∈ xs, h (W i)) (lose : ∀ f, ¬h (N f))
    (fixed : ∀ i ∈ xs, ∀ f, g (W i) = g (N f))
    (hole : ∀ i ∈ xs, ∀ f y, W i y = true → y ≠ pt i (f i) → N f y = true)
    (back : ∀ f y, R y = true → N f y = true)
    (wired : ∀ i ∈ xs, ∀ j z, pt i j ∈ A j z → (A j z).length ≠ 1)
    (hit : ∀ i ∈ xs, ∀ j z, pt i j ∈ A j z → 2 ≤ (A j z).length →
      (A j z).length ≤ D → b j z = 1 → ∃ y ∈ A j z, R y = true)
    (pair : ∀ i ∈ xs, ∀ j z, pt i j ∈ A j z → 2 ≤ (A j z).length →
      (A j z).length ≤ D → cnt (W i) (A j z) ≤ 1)
    (high : ∀ j z, D < (A j z).length → cut j z ≤ cnt R (A j z))
    (sparse : ∀ i ∈ xs, ∀ j z, pt i j ∈ A j z → 2 ≤ (A j z).length →
      D < (A j z).length → cnt (W i) (A j z) ≤ cut j z) :
    ∃ p n, h p ∧ ¬h n ∧ g p = g n ∧
      ∀ j, answers A b read p j = true → answers A b read n j = true := by
  apply WitnessColor.simultaneous first js allJ cs xs distinct many h g
    (answers A b read) W N cover win lose fixed
  intro i hi f
  apply mono
  intro z
  simp only [data,decide_eq_true_eq]
  exact keep (W i) (N f) R (pt i (f i)) _ _ D (cut (f i) z)
    (hole i hi f) (back f) (wired i hi _ z) (hit i hi _ z) (pair i hi _ z)
    (high _ z) (sparse i hi _ z)

#print axioms cnt_le
#print axioms keep
#print axioms compare
end ThresholdSlots
