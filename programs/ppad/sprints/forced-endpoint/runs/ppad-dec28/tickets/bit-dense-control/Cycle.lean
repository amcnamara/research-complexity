import Std

/- The appended flags live on one directed cycle. A certificate that the
   orbit of the guarded index covers all flags is supplied by the layout. -/
namespace DenseCycle

variable {X D I : Type}

def walk (next : I → I) (a : I) : Nat → I
  | 0 => a
  | n+1 => next (walk next a n)

structure V (X D I : Type) where
  base : X
  data : D → Prop
  flag : I → Prop
  copy : I → Prop
  guard : Prop

def blank (u : X) : V X D I :=
  ⟨u, (fun _ => False), (fun _ => False), (fun _ => False), False⟩

variable (S P : X → X) (data : X → D → Prop)
    (bad : (D → Prop) → I → Prop) (σ π : I → I) (a : I)

def succ (u : V X D I) : V X D I :=
  ⟨S u.base, data u.base, (fun _ => False),
    (fun i => u.flag (σ i)), u.flag a ∧ ¬u.guard⟩

def pred (v : V X D I) : V X D I :=
  ⟨P v.base, (fun _ => False), (fun i => v.copy (π i) ∨ bad v.data i),
    (fun _ => False), v.guard⟩

theorem propagate (next : I → I) (c err : I → Prop) (h : Prop)
    (cycle : ∀ i, ∃ n, walk next a n = i)
    (eq : ∀ i, c i ↔ c (next i) ∨ err i) (stop : h ↔ c a ∧ ¬h) :
    (∀ i, ¬c i) ∧ (∀ i, ¬err i) ∧ ¬h := by
  have hn : ¬h := fun hh => (stop.mp hh).2 hh
  have clear (n : Nat) : ¬c (walk next a n) := by
    induction n with
    | zero => exact fun ha => hn (stop.mpr ⟨ha, hn⟩)
    | succ n ih => exact fun hc => ih ((eq _).mpr (.inl hc))
  have allClear (i : I) : ¬c i := by
    obtain ⟨n, rfl⟩ := cycle i
    exact clear n
  exact ⟨allClear, fun i he => allClear i ((eq i).mpr (.inr he)), hn⟩

theorem allTails (cycle : ∀ i, ∃ n, walk (fun j => σ (π j)) a n = i) (u : V X D I) :
    pred P bad π (succ S data σ a u) = u ↔
    P (S u.base) = u.base ∧ (∀ i, ¬bad (data u.base) i) ∧ u = blank u.base := by
  obtain ⟨x, d, c, v, h⟩ := u
  simp only [succ, pred, blank, V.mk.injEq, true_and]
  constructor
  · rintro ⟨hb, hd, hc, hv, hh⟩
    have all := propagate a (fun j => σ (π j)) c (bad (data x)) h cycle
      (fun i => Iff.of_eq (congrFun hc.symm i)) (Iff.of_eq hh.symm)
    exact ⟨hb, all.2.1, hd.symm, funext (fun i => propext (iff_false_intro (all.1 i))),
      hv.symm, propext (iff_false_intro all.2.2)⟩
  · rintro ⟨hb, he, rfl, rfl, rfl, rfl⟩
    simp [hb, he]

theorem next (x : X) :
    succ S data σ a (blank x) =
      ⟨S x, data x, (fun _ => False), (fun _ => False), False⟩ := by
  simp [succ, blank]

end DenseCycle
#print axioms DenseCycle.propagate
#print axioms DenseCycle.allTails
#print axioms DenseCycle.next
